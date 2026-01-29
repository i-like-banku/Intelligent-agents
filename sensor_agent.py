from spade.agent import Agent
from spade.behaviour import PeriodicBehaviour
import asyncio
from environment import get_disaster_severity

class SensorAgent(Agent):
    class SenseBehaviour(PeriodicBehaviour):
        async def run(self):
            severity = get_disaster_severity()
            print(f"[SensorAgent] Detected disaster severity: {severity}")

    async def setup(self):
        print("SensorAgent started")
        self.add_behaviour(self.SenseBehaviour(period=4))

async def main():
    agent = SensorAgent("sensor@jabbers.one", "sensorpass")
    await agent.start(auto_register=True)
    print("SensorAgent is now running. Press CTRL+C to stop.")
    
    try:
        while True:
            await asyncio.sleep(1)
    except KeyboardInterrupt:
        print("\nStopping SensorAgent...")
        await agent.stop()

if __name__ == "__main__":
    asyncio.run(main())