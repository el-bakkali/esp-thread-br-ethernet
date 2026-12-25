# Updating, going back and selling

Nothing updates by itself. You choose when to install.

## Get told about new releases

On the GitHub repository, press **Watch > Custom > Releases**.

A new release is built automatically and **not tested**. If everything works, you can skip it.

GitHub pauses the weekly check after 60 days without changes to the repository. It emails you first;
you can switch it on again in the **Actions** tab.

## Update

Follow [Install](Install), but leave **Erase device unticked**. Your Thread network and devices are kept.

## Go back to an older release

1. Download the `.bin` files of that release, except `thread-br-ethernet-full.bin`.
2. In that folder, run:

   ```
   python -m esptool --chip esp32s3 --port COM5 write-flash 0x0 bootloader.bin 0x8000 partition-table.bin 0xf000 ota_data_initial.bin 0x20000 esp_ot_br.bin 0x420000 web_storage.bin 0x452000 rcp_fw.bin
   ```

   This keeps your Thread network. Check the offsets against that release's `manifest.json`.

To undo this firmware completely, restore your [backup](Back-up-the-board).

## Before selling or giving away the board

1. Install again from the install page with **Erase device ticked**. This removes your network keys and all
   settings.
2. In Home Assistant, remove the border router and the saved Thread network.

Your Thread devices stop working without a border router, so move or reset them first.
