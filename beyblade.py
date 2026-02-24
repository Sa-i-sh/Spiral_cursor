import math
import pyautogui
import keyboard
import time
import threading

running = False
direction = 1

def spiral_motion():
    global running, direction

    try:
        print("Spiral started")

        width, height = pyautogui.size()
        center_x = width // 2
        center_y = height // 2

        t = 0
        max_radius = min(width, height) // 2 - 10
        radius = 0

        while running:
            radius = direction * 3 * t

            x = center_x + radius * math.cos(t)
            y = center_y + radius * math.sin(t)

            if x <= 0 or x >= width or y <= 0 or y >= height:
                direction *= -1
                t = 0
                continue

            pyautogui.moveTo(x, y)
            t += 0.5
            time.sleep(0.01)

    except Exception as e:
        print(f"Error: {e}")
        running = False

def start_motion():
    global running, direction
    if not running:
        running = True
        threading.Thread(target=spiral_motion, daemon=True).start()

def stop_motion():
    global running
    running = False

def main():
    keyboard.add_hotkey("ctrl+enter+s", start_motion)
    keyboard.add_hotkey("esc", stop_motion)

    print("Press CTRL + ENTER + S to start the spiral")
    print("Press ESC to stop the spiral")
    keyboard.wait()

if __name__ == "__main__":
    main()