# Back up the board

A backup lets you put the board back exactly as it was. Skip this page if you know the board is blank.

1. Connect the board's **USB2** port (the ESP32-S3 one) to your computer.
2. Find its port name: on Windows, **Device Manager > Ports (COM & LPT)**, for example `COM5`.
3. Install the flashing tool (needs [Python](https://www.python.org/downloads/)):

   ```
   pip install esptool
   ```

4. Check the flash size. Replace `COM5` with your port:

   ```
   python -m esptool --port COM5 flash-id
   ```

   It must say **8MB** or more. This firmware does not fit boards with 4 MB.

5. Save a copy of everything on the board:

   ```
   python -m esptool --port COM5 read-flash 0 ALL board-backup.bin
   ```

Keep `board-backup.bin` private: it can contain Wi-Fi passwords and Thread keys.

## Put the backup back

```
python -m esptool --port COM5 write-flash 0 board-backup.bin
```

Next: [Install](Install)
