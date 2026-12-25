#!/usr/bin/env python3
"""Build Espressif's Thread border router with Ethernet enabled.

Run inside an ESP-IDF environment. Follows Espressif's tools/ci/build_launchpad.sh
(8 MB variant) and adds sdkconfig.ethernet. Output goes to dist/.
"""

import hashlib
import json
import os
import shutil
import struct
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BUILD = ROOT / "build"
DIST = ROOT / "dist"
UPSTREAM_URL = "https://github.com/espressif/esp-thread-br.git"
# Offset and size of the settings area, which holds the Thread network.
NVS = (0x9000, 0x6000)


def run(*args, cwd=None):
    subprocess.run([str(a) for a in args], cwd=cwd, check=True)


def output(*args, cwd=None):
    return subprocess.check_output([str(a) for a in args], cwd=cwd, text=True).strip()


def idf(*args):
    run(sys.executable, Path(os.environ["IDF_PATH"]) / "tools" / "idf.py", *args)


def fetch_upstream(commit):
    src = BUILD / "esp-thread-br"
    if not (src / ".git").is_dir():
        src.mkdir(parents=True, exist_ok=True)
        run("git", "init", "-q", cwd=src)
        run("git", "remote", "add", "origin", UPSTREAM_URL, cwd=src)
    run("git", "fetch", "-q", "--depth", "1", "origin", commit, cwd=src)
    run("git", "-c", "advice.detachedHead=false", "checkout", "-q", "FETCH_HEAD", cwd=src)
    return src


def main():
    if "IDF_PATH" not in os.environ:
        sys.exit("IDF_PATH is not set. Open an ESP-IDF terminal first.")
    pins = json.loads((ROOT / "upstream.json").read_text())
    idf_path = Path(os.environ["IDF_PATH"])
    idf_version = output(sys.executable, idf_path / "tools" / "idf.py", "--version").split()[-1]
    if idf_version != pins["esp_idf"]:
        sys.exit(f"ESP-IDF is {idf_version}, this build expects {pins['esp_idf']}.")

    src = fetch_upstream(pins["esp_thread_br"])
    br_commit = output("git", "rev-parse", "HEAD", cwd=src)
    project = src / "examples" / "basic_thread_border_router"
    rcp_build = BUILD / "rcp"
    br_build = BUILD / "br"
    br_build.mkdir(parents=True, exist_ok=True)

    # The ESP32-H2 radio firmware is built first: the main firmware carries a copy of it.
    idf("-C", idf_path / "examples" / "openthread" / "ot_rcp", "-B", rcp_build,
        "-D", f"SDKCONFIG={rcp_build / 'sdkconfig'}", "-D", "IDF_TARGET=esp32h2", "build")

    rcp_config = br_build / "sdkconfig.rcp"
    rcp_config.write_text(f'CONFIG_RCP_SRC_DIR="{rcp_build.as_posix()}"\n')
    defaults = ";".join(p.as_posix() for p in (
        project / "sdkconfig.defaults", ROOT / "sdkconfig.ethernet", rcp_config))
    components = ";".join((src / "components" / name).as_posix()
                          for name in ("esp_ot_cli_extension", "esp_rcp_update"))
    # A leftover sdkconfig would silently override changed settings.
    (br_build / "sdkconfig").unlink(missing_ok=True)
    idf("-C", project, "-B", br_build,
        "-D", f"SDKCONFIG={br_build / 'sdkconfig'}", "-D", "IDF_TARGET=esp32s3",
        "-D", f"EXTRA_COMPONENT_DIRS={components}",
        "-D", f"SDKCONFIG_DEFAULTS={defaults}", "build")

    check_settings(br_build / "sdkconfig", project / "sdkconfig.defaults")
    package(br_build, br_commit, idf_version)


def settings(path):
    values = {}
    for line in path.read_text().splitlines():
        if line.startswith("CONFIG_"):
            key, value = line.split("=", 1)
            values[key] = value
    return values


def check_settings(sdkconfig, upstream_defaults):
    """Kconfig silently drops names it does not know, so compare with the result."""
    result = settings(sdkconfig)

    def missing(path):
        return [f"{key}={value}" for key, value in settings(path).items()
                if result.get(key, "n") != value]

    ours = missing(ROOT / "sdkconfig.ethernet")
    if ours:
        sys.exit("These settings from sdkconfig.ethernet did not take effect:\n  "
                 + "\n  ".join(ours))
    print("\nEspressif settings that did not take effect:")
    for line in missing(upstream_defaults):
        print(f"  {line}")


def check_update_keeps_settings(br_build, parts):
    table = (br_build / "partition_table" / "partition-table.bin").read_bytes()
    areas = {}
    for start in range(0, len(table), 32):
        magic, _, _, offset, size, label, _ = struct.unpack_from("<HBBII16sI", table, start)
        if magic != 0x50AA:
            break
        areas[label.rstrip(b"\0").decode()] = (offset, size)
    if areas.get("nvs") != NVS:
        sys.exit("The settings area has moved: updating would lose the Thread network.")
    for part in parts:
        end = part["offset"] + (DIST / part["path"]).stat().st_size
        if part["offset"] < sum(NVS) and end > NVS[0]:
            sys.exit(f"{part['path']} overwrites the settings area.")


def package(br_build, br_commit, idf_version):
    shutil.rmtree(DIST, ignore_errors=True)
    DIST.mkdir()
    full = DIST / "thread-br-ethernet-full.bin"
    idf("-C", BUILD / "esp-thread-br" / "examples" / "basic_thread_border_router",
        "-B", br_build, "merge-bin", "-o", full)

    # Separate parts skip the settings area, so an update keeps the Thread network.
    flash = json.loads((br_build / "flasher_args.json").read_text())
    parts = []
    for offset, name in sorted(flash["flash_files"].items(), key=lambda item: int(item[0], 16)):
        source = br_build / name
        shutil.copy(source, DIST / source.name)
        parts.append({"path": source.name, "offset": int(offset, 16)})
    check_update_keeps_settings(br_build, parts)
    manifest = {
        "name": "ESP Thread Border Router (Ethernet)",
        "version": br_commit[:8],
        "new_install_prompt_erase": True,
        "builds": [{"chipFamily": "ESP32-S3", "parts": parts}],
    }
    (DIST / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    (DIST / "versions.txt").write_text(f"esp-thread-br: {br_commit}\nesp-idf: {idf_version}\n")
    sums = [f"{hashlib.sha256(f.read_bytes()).hexdigest()}  {f.name}"
            for f in sorted(DIST.iterdir())]
    (DIST / "SHA256SUMS").write_text("\n".join(sums) + "\n")
    print(f"\nDone. Files are in {DIST}")


if __name__ == "__main__":
    main()
