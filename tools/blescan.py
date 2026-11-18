# BLE test B1. Scans for nearby BLE 
# devices for 5 seconds and finds the ECExo bridge.

import asyncio
from bleak import BleakScanner

async def scanDevices():
    devices = await BleakScanner.discover(timeout=5)

    for device in devices:
        name = device.name if device.name else "(no name)"
        marker = "  -- ECExo" if device.name == "ECExo" else ""
        print(f"{device.address}  {name}{marker}")
    
    print(f"{len(devices)} devices found")

if __name__ == "__main__":
    asyncio.run(scanDevices())