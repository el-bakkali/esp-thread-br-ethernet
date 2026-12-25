# Install

## Connect the hardware

1. Unplug everything.
2. Fit the Sub-Ethernet add-on onto the board's long pin header.
3. Leave the add-on's three small switches **OFF** (the default).
4. Plug a network cable from your router into the add-on.

## Flash it from the browser

1. Open the [install page](https://el-bakkali.github.io/esp-thread-br-ethernet/) in Chrome or Edge.
2. Connect the **USB2** port (ESP32-S3) to your computer.
3. Press **Install**, pick the board's port, then choose to install in the window that opens.
4. For a first install, tick **Erase device**.
5. Wait until it says the install is complete. Press the ESP32-S3 **Reset** button if nothing happens.

## First start

The board updates its radio chip (the ESP32-H2), gets an address from your router and creates a new
Thread network with random keys, named `ESP-BR-XXXX`.

Give it a minute, then open <http://esp-ot-br.local>. If that does not open, find the board's IP address
in your router's list of devices and open that instead.

Tip: reserve that address in your router, so it never changes.

Next: [Add it to Home Assistant](Home-Assistant)
