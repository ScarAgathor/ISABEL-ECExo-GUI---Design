# Edidiong Ekong (EE)
# Finds the ECExo server from its BLE advertisement, then receives telemetry and checks that no values are missed.

import asyncio
from bleclient import findDevice, streamTelemetry

TEST_SECONDS = 30

expected = None  
received = 0   
missed = 0  

def onValue(value):
    global expected, received, missed

    received += 1
    print(f"rx: {value}")

    if expected is not None and value != expected:
        missed += (value - expected) % 256
        print(f"Missed expected: {expected} | received: {value}")

    expected = (value + 1) % 256

async def run():
    print("Scanning for ECExo...")
    device = await findDevice()

    if device is None:
        print("ECExo not found")
        return

    print(f"Found {device.name} at {device.address}")
    await streamTelemetry(device, onValue, TEST_SECONDS)
    print(f"Done. Received {received}, missed {missed}")

if __name__ == "__main__":
    asyncio.run(run())