import spade
from spade.agent import Agent
from spade.behaviour import CyclicBehaviour
import asyncio

class BasicAgent(Agent):
    class BasicBehaviour(CyclicBehaviour):
        async def run(self):
            print("Basic Agent is running...")
            await asyncio.sleep(5)

    async def setup(self):
        print("Agent starting...")
        self.add_behaviour(self.BasicBehaviour())

async def main():
    agent = BasicAgent("basicagent@localhost", "password123")
    await agent.start()
    print("Agent is now running. Press ENTER to stop.")
    
    # Keep it running
    await asyncio.sleep(1)  # Give it a moment to start
    input()  # Wait for user input
    
    await agent.stop()

if __name__ == "__main__":
    asyncio.run(main())