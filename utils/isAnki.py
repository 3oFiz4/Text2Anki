import subprocess
import platform

def exist():
    # Get the operating system
    os_type = platform.system()

    try:
        if os_type == "Windows":
            # Use 'tasklist' for Windows
            output = subprocess.check_output('tasklist', encoding='utf-8')
            return 'anki.exe' in output  # Check for "anki.exe"
        
        elif os_type in ["Darwin", "Linux"]:
            # Use 'ps aux' for macOS and Linux
            output = subprocess.check_output(['ps', 'aux'], encoding='utf-8')
            return 'anki' in output  # Check for "anki"

        else:
            print("Unsupported operating system.")
            return False

    except subprocess.CalledProcessError:
        print("Error occurred while checking processes.")
        return False  # Command failed