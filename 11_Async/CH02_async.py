import asyncio
import time

async  def brew_chai(name):
    print(f"Brewing {name} chai...")
    await asyncio.sleep(2)
    # time.sleep(2)
    print(f"{name} Chai is ready!")

async def main():
    await asyncio.gather(brew_chai("Masala"), 
                         brew_chai("Ginger"), 
                         brew_chai("Lemon"))

start  = time.time()
asyncio.run(main())
end = time.time()

print(f"Time taken: {end - start}")

# Output with time.sleep(2):
# Brewing Masala chai...
# Masala Chai is ready!
# Brewing Ginger chai...
# Ginger Chai is ready!
# Brewing Lemon chai...
# Lemon Chai is ready!
# Time taken: 6.007457971572876

# Output with asyncio.sleep(2): non-blocking code even though runs on single thread single process.
# Brewing Masala chai...
# Brewing Ginger chai...
# Brewing Lemon chai...
# Masala Chai is ready!
# Ginger Chai is ready!
# Lemon Chai is ready!
# Time taken: 2.016669273376465