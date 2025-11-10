import pyautogui

def open_facebook():
    pyautogui.hotkey('ctrl', 't')  # Open a new tab
    pyautogui.write('https://www.facebook.com')  # Type the URL
    pyautogui.press('enter')  # Press Enter
    pyautogui.sleep(10)  # Wait for the page to load
    vermais_location = pyautogui.locateOnScreen("vermais.png")
    if vermais_location:
        pyautogui.click(vermais_location)  # Click on the "Ver mais" link
    pyautogui.sleep(5)  # Wait for the page to load

if __name__ == "__main__":
    open_facebook()