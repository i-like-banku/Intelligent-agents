import asyncio
from environment import get_disaster_severity

class SensorAgent:
    def __init__(self, name):
        self.name = name
        self.running = False
    
    async def sense_behaviour(self):
        while self.running:
            severity = get_disaster_severity()
            print(f"[{self.name}] Detected disaster severity: {severity}")
            await asyncio.sleep(4)
    
    async def start(self):
        print(f"{self.name} started")
        self.running = True
        await self.sense_behaviour()
    
    def stop(self):
        self.running = False

async def main():
    agent = SensorAgent("SensorAgent")
    print("SensorAgent is now running. Press CTRL+C to stop.")
    
    try:
        await agent.start()
    except KeyboardInterrupt:
        agent.stop()
        print("\nSensorAgent stopped")

if __name__ == "__main__":
    asyncio.run(main())