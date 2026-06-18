import asyncio

# basic example

async def brew_chai():
    print("Brewing chai...")
    await asyncio.sleep(2)
    print("Chai is ready!")


async def main():
    await brew_chai()


asyncio.run(main())