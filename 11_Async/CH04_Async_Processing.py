from concurrent.futures import ProcessPoolExecutor
import time
import asyncio
import os

def check_stock(item, delay):
    now = time.strftime("%H:%M:%S")
    print(f"[{now}] Process: {os.getpid()} - Checking stock for {item}...")
    time.sleep(delay)
    now = time.strftime("%H:%M:%S")
    print(f"[{now}] Process: {os.getpid()} - Finished checking stock for {item}")
    return f"{item} is in stock!"

async def main():
    items = [("Laptop", 2), ("Smartphone", 3), ("Headphones", 3)]

    loop = asyncio.get_running_loop()

    with ProcessPoolExecutor(max_workers=2) as executor_pool:

        task1 = loop.run_in_executor(executor_pool, check_stock, items[0][0], items[0][1])
        task2 = loop.run_in_executor(executor_pool, check_stock, items[1][0], items[1][1])
        task3 = loop.run_in_executor(executor_pool, check_stock, items[2][0], items[2][1])

        results = await asyncio.gather(task1, task2, task3)

        print("All stock checks completed.")
        print(results)

if __name__ == "__main__":
    asyncio.run(main())
    