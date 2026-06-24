from pynput import keyboard
import time

start_time = None

def on_press(key):
    global start_time
    
    if hasattr(key, 'char') and key.char == 'q':
        if start_time is None:
            start_time = time.time()
            print("Timer started...")
        else:
            elapsed = time.time() - start_time
            print(f"Elapsed time: {elapsed:.2f} seconds")
            start_time = None

with keyboard.Listener(on_press=on_press) as listener:
    listener.join()