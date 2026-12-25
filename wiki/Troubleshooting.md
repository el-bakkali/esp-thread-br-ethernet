# Troubleshooting

**The computer does not show a port**
Use a USB cable that carries data, and the **USB2** port. Then force download mode: hold the ESP32-S3
**Boot** button, press and release **Reset**, release **Boot**.

**The web page does not open**
Check that the network cable is in and the lights next to it are on. Check that the add-on's switches
are OFF. Look for the board in your router's list of devices and open its IP address.

**No Thread network**
Thread starts only after the board has a network address. Fix the network first, then press **Reset**.

**See what the board is doing**
On the install page, press **Install**, pick the port and choose **Logs & Console**. Then press the
ESP32-S3 **Reset** button. Remove any keys or addresses before sharing a log.

**My devices are gone after installing**
**Erase device** was ticked, so the board made a new network. Add the devices again.
