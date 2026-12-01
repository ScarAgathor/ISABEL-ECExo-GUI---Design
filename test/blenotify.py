# Connects to the ECExo server, subscribes to telemetry notifications and checks that the counter arrives.

# Sources:
#  bleak library (MIT).

import asyncio
from bleak import BleakClient

ADDRESS = "30:C9:22:D1:CF:3A"
SERVICE_UUID = "9b7658f0-8ea5-4617-9ba1-8cfb9ba51fff"
TELEM_UUID = "c818ca76-c497-4149-ad98-d50f8f618016"
TEST_SECONDS = 30

expected = None 
received = 0  
missed = 0      

def onNotify(sender, data):
    global expected, received, missed

    value = data[0]
    received += 1
    print(f"rx: {value}")

    if expected is not None and value != expected:
        missed += (value - expected) % 256
        print(f"Missed expected: {expected} | received: {value}")

    expected = (value + 1) % 256

async def main():
    print(f"Connecting to {ADDRESS}...")

    async with BleakClient(ADDRESS) as client:
        print(f"Connected. MTU: {client.mtu_size}")

        await client.start_notify(TELEM_UUID, onNotify)
        await asyncio.sleep(TEST_SECONDS)
        await client.stop_notify(TELEM_UUID)

    print(f"Done. Received {received}, missed {missed}")

if __name__ == "__main__":
    asyncio.run(main())