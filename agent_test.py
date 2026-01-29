from spade.agent import Agent
from spade.behaviour import CyclicBehaviour
import asyncio

class BasicAgent(Agent):
    class MyBehaviour(CyclicBehaviour):
        async def run(self):
            print("Basic Agent is running...")
            await asyncio.sleep(5)

    async def setup(self):
        print("Basic Agent started")
        self.add_behaviour(self.MyBehaviour())

if __name__ == "__main__":
    # 👇 THIS IS WHERE YOU CREATE THE LOGIN DETAILS
    jid = "basicagent@localhost"
    password = "password123"

    agent = BasicAgent(jid, password)
    agent.start().result()

    input("Press ENTER to stop the agent\n")
    agent.stop()
