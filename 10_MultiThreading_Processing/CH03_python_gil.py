"""
============================================================
  PYTHON GIL - Simple Examples for Beginners
  One concept at a time. No jargon. Just code + analogies.
============================================================
"""

import threading
import time


# ============================================================
# CONCEPT 1: What is a Thread?
# ============================================================
# ANALOGY: You are cooking breakfast.
#   - Making tea  = Task 1
#   - Making toast = Task 2
#
# Normally (no threads): Make tea FULLY, THEN make toast.
# With threads: Start tea, while tea brews, start toast. Both happen together.
#
# A thread = a separate worker doing a task in the background.
# ============================================================

print("=" * 50)
print("CONCEPT 1: What is a Thread?")
print("=" * 50)

def make_tea():
    print("  [Tea]   Starting to brew tea...")
    time.sleep(2)               # tea takes 2 seconds
    print("  [Tea]   Tea is ready!")

def make_toast():
    print("  [Toast] Putting bread in toaster...")
    time.sleep(1)               # toast takes 1 second
    print("  [Toast] Toast is ready!")


# Without threads (sequential - one after another)
print("\nWithout Threads (Sequential):")
start = time.time()
make_tea()
make_toast()
print(f"Total time: {time.time() - start:.1f} seconds")   # ~3 seconds


# With threads (both happen at the same time)
print("\nWith Threads (Concurrent):")
start = time.time()

thread1 = threading.Thread(target=make_tea)
thread2 = threading.Thread(target=make_toast)

thread1.start()   # start tea in background
thread2.start()   # start toast in background

thread1.join()    # wait for tea to finish
thread2.join()    # wait for toast to finish

print(f"Total time: {time.time() - start:.1f} seconds")   # ~2 seconds (saved 1 sec!)


# ============================================================
# CONCEPT 2: What is the GIL?
# ============================================================
# ANALOGY: Your kitchen has ONE gas stove.
#   Even if you have 4 chefs (threads), only ONE chef can
#   use the stove at a time. The others must wait.
#
# The GIL = the rule that says "only ONE thread runs Python
#            code at any given moment."
#
# Why? Because Python tracks memory using counters (like a
# scoreboard). If two threads update the scoreboard at the
# exact same moment, the numbers get corrupted and Python crashes.
# GIL prevents that by letting only one thread play at a time.
# ============================================================

print("\n" + "=" * 50)
print("CONCEPT 2: What is the GIL?")
print("=" * 50)

print("""
  Imagine a kitchen with 4 chefs but only 1 stove.
  
  Chef 1 uses stove --> Chef 2, 3, 4 wait
  Chef 2 uses stove --> Chef 1, 3, 4 wait
  Chef 3 uses stove --> Chef 1, 2, 4 wait
  
  This is the GIL. Only 1 thread "uses the stove" (runs Python)
  at a time. The GIL is that rule.
  
  WHY? Python keeps a counter for every object (like a scoreboard).
  If two threads changed the score at the same time, it would
  corrupt. GIL prevents that by serializing access.
""")


# ============================================================
# CONCEPT 3: When does GIL NOT hurt you? (I/O tasks)
# ============================================================
# ANALOGY: The chef puts pasta in boiling water and WAITS.
#   While WAITING (doing nothing), another chef can use the stove.
#
# When your code is WAITING (for internet, files, database),
# the GIL is RELEASED. Other threads can run during that wait.
#
# These are called I/O-bound tasks:
#   - Calling an API (waiting for response)
#   - Reading a file (waiting for disk)
#   - Querying a database (waiting for result)
# ============================================================

print("=" * 50)
print("CONCEPT 3: GIL is fine for WAITING tasks (I/O)")
print("=" * 50)

def download_file(file_name, seconds_to_download):
    """Simulates downloading a file (waiting for internet)."""
    print(f"  Downloading {file_name}...")
    time.sleep(seconds_to_download)   # <-- GIL is RELEASED here (waiting)
    print(f"  {file_name} downloaded!")


# Without threads: 3 downloads happen one by one
print("\nDownloading 3 files WITHOUT threads:")
start = time.time()
download_file("file_A.pdf", 1)
download_file("file_B.pdf", 1)
download_file("file_C.pdf", 1)
print(f"Total time: {time.time() - start:.1f}s")   # ~3 seconds


# With threads: 3 downloads happen at the same time
print("\nDownloading 3 files WITH threads:")
start = time.time()

t1 = threading.Thread(target=download_file, args=("file_A.pdf", 1))
t2 = threading.Thread(target=download_file, args=("file_B.pdf", 1))
t3 = threading.Thread(target=download_file, args=("file_C.pdf", 1))

t1.start()
t2.start()
t3.start()

t1.join()
t2.join()
t3.join()

print(f"Total time: {time.time() - start:.1f}s")   # ~1 second (3x faster!)

print("""
  Result: Threads WIN for I/O tasks because while one thread WAITS,
  the GIL is released and other threads can run.
  It's like 3 chefs all waiting for their pots to boil - simultaneously!
""")


# ============================================================
# CONCEPT 4: When DOES GIL hurt you? (CPU tasks)
# ============================================================
# ANALOGY: Now the 3 chefs aren't waiting - they're all chopping
#   vegetables HARD and FAST. But they still share ONE knife (GIL).
#   Chef 1 chops, Chef 2+3 wait. Chef 2 chops, Chef 1+3 wait.
#   No time saving at all. In fact, handing the knife back and
#   forth wastes extra time!
#
# CPU-bound tasks = tasks where your code is CALCULATING non-stop.
#   - Counting a billion numbers
#   - Sorting a huge list
#   - Heavy data processing
# ============================================================

print("=" * 50)
print("CONCEPT 4: GIL HURTS for heavy calculation (CPU tasks)")
print("=" * 50)

def count_up(name, limit):
    """Simulates heavy CPU work - just counting numbers."""
    print(f"  {name} starting to count to {limit:,}...")
    total = 0
    for i in range(limit):
        total += i
    print(f"  {name} done! Total = {total:,}")
    return total


# Without threads: count one by one
print("\nCounting WITHOUT threads:")
start = time.time()
count_up("Worker 1", 3_000_000)
count_up("Worker 2", 3_000_000)
seq_time = time.time() - start
print(f"Total time: {seq_time:.2f}s")


# With threads: STILL slow because of GIL!
print("\nCounting WITH threads (you'd expect 2x faster, but...):")
start = time.time()

t1 = threading.Thread(target=count_up, args=("Worker 1", 3_000_000))
t2 = threading.Thread(target=count_up, args=("Worker 2", 3_000_000))

t1.start()
t2.start()
t1.join()
t2.join()

thread_time = time.time() - start
print(f"Total time: {thread_time:.2f}s")

print(f"""
  Sequential : {seq_time:.2f}s
  Threaded   : {thread_time:.2f}s
  
  SURPRISE: Threading is NOT faster for pure number crunching.
  Sometimes it's even SLOWER due to the overhead of threads
  fighting over the GIL (handing the knife back and forth).
  
  This is the GIL's main limitation.
""")


# ============================================================
# CONCEPT 5: The GIL's sneaky bug - shared data is NOT safe
# ============================================================
# ANALOGY: Two cashiers (threads) share ONE cash register counter.
#   Both see the count is 100. Both add 1. Both write back 101.
#   But you expected 102! One update got lost.
#
# KEY LESSON: GIL protects Python's INTERNALS, but NOT your
# own shared variables. You must protect those yourself with a Lock.
# ============================================================

print("=" * 50)
print("CONCEPT 5: Shared data bug + how to fix it with Lock")
print("=" * 50)

# --- THE BUG ---
counter_without_lock = 0

def add_without_lock():
    global counter_without_lock
    for _ in range(10_000):
        time.sleep(0)             # <-- forces GIL to switch threads HERE
        counter_without_lock += 1   # NOT safe! Three hidden steps: read, add, write

threads = [threading.Thread(target=add_without_lock) for _ in range(5)]
for t in threads: t.start()
for t in threads: t.join()

print(f"\nWithout Lock - 5 threads each add 10,000:")
print(f"  Expected : 50,000")
print(f"  Got      : {counter_without_lock:,}  <-- often wrong! (data race)")


# --- THE FIX ---
counter_with_lock = 0
my_lock = threading.Lock()   # ONE key to a lockbox

def add_with_lock():
    global counter_with_lock
    for _ in range(10_000):
        time.sleep(0)
        with my_lock:           # Only ONE thread can be here at a time
            counter_with_lock += 1   # Now safe!

threads = [threading.Thread(target=add_with_lock) for _ in range(5)]
for t in threads: t.start()
for t in threads: t.join()

print(f"\nWith Lock - 5 threads each add 10,000:")
print(f"  Expected : 50,000")
print(f"  Got      : {counter_with_lock:,}  <-- always correct!")

print("""
  RULE: threading.Lock() is like a bathroom key.
  Only ONE person (thread) can hold the key at a time.
  Others wait outside. When done, they pass the key.
  
  Use 'with lock:' - it automatically gives back the key even if an error occurs.
""")


# ============================================================
# FINAL SUMMARY
# ============================================================

print("=" * 50)
print("FINAL SUMMARY - GIL in Plain English")
print("=" * 50)

print("""
  WHAT IS GIL?
    A rule that says: "Only ONE thread can run Python code at a time."
    Even if your computer has 8 CPUs.

  WHY DOES IT EXIST?
    To protect Python's internal memory counters from getting
    corrupted when two threads run at the exact same moment.

  WHEN DOES IT NOT MATTER?
    When your code is WAITING (for internet, files, database).
    Use: threading.Thread or ThreadPoolExecutor
    Example: calling OpenAI API, downloading files, reading DB

  WHEN DOES IT HURT?
    When your code is CALCULATING non-stop (CPU-heavy tasks).
    Use: multiprocessing (each process has its own GIL)
    Example: counting billions, image processing, ML training

  YOUR QUICK DECISION RULE:
    "Is my code waiting?"  --> Use threads (GIL doesn't hurt)
    "Is my code crunching?" --> Use multiprocessing (bypass GIL)

  BONUS RULE:
    GIL does NOT protect YOUR shared variables.
    Always use threading.Lock() for shared data.
""")