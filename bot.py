import pyautogui
import keyboard
import time

running = False

print("F6 = Start/Stop")
print("ESC = Exit")

time.sleep(2)

while True:

    # TOGGLE BOT
    if keyboard.is_pressed("f6"):
        running = not running

        print("Running:", running)

        time.sleep(0.5)

    # EXIT BOT
    if keyboard.is_pressed("esc"):
        print("Exiting...")
        break

    if running:
        try:
            # SEARCH TARGET1
            target1 = pyautogui.locateCenterOnScreen(
                'target1.png',
                confidence=0.7
            )

            if target1:

                print("Target1 detected!")

                # WAIT BEFORE CLICK
                time.sleep(4)

                pyautogui.click(target1)

                print("Clicked target1")

                # WAIT AFTER CLICK
                time.sleep(2)

                # SEARCH TARGET2
                target2 = pyautogui.locateCenterOnScreen(
                    'target2.png',
                    confidence=0.7
                )

                if target2:

                    pyautogui.click(target2)

                    print("Clicked target2")

                    time.sleep(2)

        except:
            print("Searching...")