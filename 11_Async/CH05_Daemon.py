
import time
import threading

def just_log():
    while True:
        print("Started Logging about system health in thread :!")
        time.sleep(3)
        print(f"Logged about system health in thread :!")


threading.Thread(target=just_log, daemon=True).start()

print("Main thread is exiting,  the daemon thread should also exit now.")