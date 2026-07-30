import asyncio
from mavsdk import System

async def main():
    drone = System()
    print("Connecting to drone...")

    await drone.connect(system_address="udpin://0.0.0.0:14540")
    print("Waiting for connection...")

    async for state in drone.core.connection_state():
        if state.is_connected:
            print(f"Connected to drone with UUID: {state.uuid}")
            break

if __name__ == "__main__":
    asyncio.run(main())