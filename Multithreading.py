import threading
import time

def print_numbers():
    for i in range(5):
        print("Number:", i)
        time.sleep(1)  # simulate waiting

def print_letters():
    for c in "ABCDE":
        print("Letter:", c)
        time.sleep(1)

# Create two threads
t1 = threading.Thread(target=print_numbers)
t2 = threading.Thread(target=print_letters)

# Start both threads
t1.start()
t2.start()

# Wait for both to finish
t1.join()
t2.join()

print("Done!")
