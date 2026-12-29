# ESP Thread Border Router with Ethernet

Firmware for Espressif's **ESP Thread Border Router** board (ESP32-S3 + ESP32-H2) with the
**Sub-Ethernet** add-on, so Home Assistant can use Thread and Matter-over-Thread devices with the
board on a network cable.

It is Espressif's [esp-thread-br](https://github.com/espressif/esp-thread-br) `basic_thread_border_router`
with its web page unchanged. Their code is not copied or edited here: the build downloads it and adds
[sdkconfig.ethernet](sdkconfig.ethernet). Espressif's own browser firmware connects over Wi-Fi only.

> **Status:** tested on one board (16 MB flash): it installs from the browser, connects over Ethernet,
> serves the web page, keeps its Thread network after a restart and works with Home Assistant, where it
> joined an existing Apple Thread network. Matter devices are **not yet tested**.

<p align="center">
  <img
    src="https://github.com/user-attachments/assets/086b52ec-18d4-4bbe-80cc-8d0c3ff8cae5"
    alt="Annotated circuit board"
    width="500"
  >
</p>

## What you need

- ESP Thread Border Router board with at least 8 MB flash, plus the Sub-Ethernet add-on
- USB-C data cable, and a computer with Chrome or Edge
- Network cable to your router
- Home Assistant, and a phone with the Home Assistant app

## Steps

1. [Back up the board](../../wiki/Back-up-the-board)
2. [Install](../../wiki/Install) from the [install page](https://el-bakkali.github.io/esp-thread-br-ethernet/)
3. [Add it to Home Assistant](../../wiki/Home-Assistant)

Later: [updating, going back and selling the board](../../wiki/Updating) and
[troubleshooting](../../wiki/Troubleshooting).

## Good to know

- **The web page has no login.** Anyone on your network can see and change the Thread network,
  including its keys. Do not expose it to the internet.
- Wi-Fi is off in this build.
- Thread starts only after the board has a network address, so plug in the cable first.

## Releases

A GitHub Actions workflow builds and publishes a [release](../../releases) and the install page when
the build files change. Every Monday it also checks Espressif's code and publishes a new release if it
changed. Those releases are **not tested**. ESP-IDF stays at the version in [upstream.json](upstream.json).

To set up your own copy: in **Settings > Pages**, set the source to **GitHub Actions**, then run
**Actions > Release > Run workflow**.

## Build it yourself

In an ESP-IDF 6.1.1 terminal with the `esp32s3` and `esp32h2` tools installed:

```
python build.py
```

The files are written to `dist/`.

## Licence

The firmware is built from [esp-thread-br](https://github.com/espressif/esp-thread-br) (Apache 2.0),
ESP-IDF and OpenThread, under their own licences.
