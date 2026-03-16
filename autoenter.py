import keyboard
import time
import threading

running = False

def auto_enter():
    global running
    while running:
        keyboard.press_and_release("enter")
        time.sleep(0.1)  

def toggle():
    global running
    if not running:
        print("Automatikus ENTER indítva!")
        running = True
        threading.Thread(target=auto_enter, daemon=True).start()
    else:
        running = False
        print("Automatikus ENTER leállítva!")

keyboard.add_hotkey("F2", toggle)

print("F2 = indítás/leállítás")
print("CTRL + C = kilépés")

keyboard.wait()  
