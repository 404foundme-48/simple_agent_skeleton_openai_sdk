import asyncio
import __init__  
from agents import Runner
from request_agent import request_agent
from database import init_db


async def main() -> None:
    print("Helpdesk Agent CLI. Type 'quit' to exit.")
    init_db()
    while True:
        try:
            prompt = input("You: ").strip()
            if not prompt:
                continue
            if prompt.lower() in {"quit", "exit"}:
                print("Bye!")
                return
            result = await Runner.run(request_agent, prompt)
            output = getattr(result, "final_output", None) or str(result)
            print(f"Agent: {output}")
        except KeyboardInterrupt:
            print("\nBye!")
            return


if __name__ == "__main__":
    asyncio.run(main())


