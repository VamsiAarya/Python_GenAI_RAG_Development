from concurrent.futures import ThreadPoolExecutor
import time
import asyncio
import threading

def check_stock(item, delay):
    now = time.strftime("%H:%M:%S")
    thread = threading.current_thread()
    print(f"[{now}] Thread {thread.name} (id {threading.get_ident()}) - Checking stock for {item}...")
    time.sleep(delay)
    now = time.strftime("%H:%M:%S")
    print(f"[{now}] Thread {thread.name} (id {threading.get_ident()}) - Finished checking stock for {item}")
    return f"{item} is in stock!"


async def main():
    items = [("Laptop", 2), ("Smartphone", 3), ("Headphones", 3)]

    loop = asyncio.get_event_loop()

    with ThreadPoolExecutor(max_workers=2) as executor_pool:

        task1 = loop.run_in_executor(executor_pool, check_stock, items[0][0], items[0][1])
        task2 = loop.run_in_executor(executor_pool, check_stock, items[1][0], items[1][1])
        task3 = loop.run_in_executor(executor_pool, check_stock, items[2][0], items[2][1])

        results = await asyncio.gather(task1, task2, task3)

        print("All stock checks completed.")
        print(results)
    

if __name__ == "__main__":
    asyncio.run(main())