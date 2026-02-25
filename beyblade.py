import math
import pyautogui
import keyboard
import time
import threading

running = False

def spiral_motion():
    global running

    try:
        print("Spiral started")

        width, height = pyautogui.size()
        center_x, center_y = pyautogui.position()

        max_radius = min(center_x, center_y, width - center_x, height - center_y) - 10
        t = 0
        radius = 0
        radius_step = 2
        angle_step = 0.15

        growing = True

        while running:
            x = center_x + radius * math.cos(t)
            y = center_y + radius * math.sin(t)

            pyautogui.moveTo(x, y)
            
            t += angle_step

            if growing:
                radius += radius_step
                if radius >= max_radius:
                    growing = False
            else:
                radius -= radius_step
                if radius <= 0:
                    growing = True
                    
            time.sleep(0.01)

    except Exception as e:
        print(f"Error: {e}")
        running = False

def start_motion():
    global running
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