# Client with manges BLE connection to the ESP

import asyncio
from bleak import BleakScanner, BleakClient

SERVICE_UUID = "9b7658f0-8ea5-4617-9ba1-8cfb9ba51fff"
TELEM_UUID = "c818ca76-c497-4149-ad98-d50f8f618016"

async def findDevice(timeout=5):
    devices = await BleakScanner.discover(timeout=timeout, service_uuids=[SERVICE_UUID])
    return devices[0] if devices else None

async def streamTelemetry(device, on_value, seconds):
    async with BleakClient(device) as client:
        print(f"Connected. MTU: {client.mtu_size}")

        await client.start_notify(TELEM_UUID, lambda sender, data: on_value(data[0]))
        await asyncio.sleep(seconds)
        await client.stop_notify(TELEM_UUID)

