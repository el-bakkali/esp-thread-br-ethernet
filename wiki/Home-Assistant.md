# Add it to Home Assistant

The board, Home Assistant and your phone must be on the same network, with IPv6 enabled.

You do not need to choose a network name, key, channel or PAN ID: the board has already created them.

1. In Home Assistant, open **Settings > Devices & services > Add integration**.
2. Add **Open Thread Border Router**. For the URL, enter the board's address with the port, for example
   `http://192.168.1.50:80`.
3. Open the **Thread** integration, press **Configure** and set this network as the **preferred** network.
4. On that screen, send the network credentials to your phone.

## Add a Matter device

1. Add the **Matter** integration if Home Assistant does not have it yet.
2. In the Home Assistant app on your phone, add a device, choose Matter and scan the code on the device.

Keep the phone near the device while adding it.

More detail: [Home Assistant Thread documentation](https://www.home-assistant.io/integrations/thread/).

If you also use Zigbee, put Zigbee and Thread on channels far apart, because both use the 2.4 GHz band.
The board's web page shows its Thread channel.
