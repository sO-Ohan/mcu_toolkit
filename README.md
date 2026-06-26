# MCU Toolkit

A versatile toolkit for managing microcontrollers, specifically tailored for ESP-based devices, using `esptool` and `pio` (PlatformIO).

## Requirements
- Python 3
- PlatformIO (`pio`)
- `esptool`

Install dependencies using:
```bash
pip install -r requirements.txt
```

## How to Run

1. **Navigate to the Project**
Whenever you open a new terminal, you'll need to go to the directory where the toolkit is saved:
```bash
cd ~/Documents/scripts/mcu_toolkit
```

2. **Run the Script**
The script has four main actions. It will usually auto-detect your connected device (like an ESP8266 on `/dev/ttyUSB0`), but you can also manually specify a port using `-p /dev/ttyUSB0` if you have multiple devices connected.

Here are the commands you can run:

**Detect Devices**
Scans all connected ports and identifies ESP devices automatically.
```bash
./mcu_toolkit.py detect
```

**Get Device Info**
Gathers specific device information, including the chip type, features, crystal frequency, MAC address, and flash size.
```bash
./mcu_toolkit.py info
```

**Test Connectivity**
Runs a quick check to see if the device is responsive (it essentially asks the chip for its ID).
```bash
./mcu_toolkit.py test
```

**Erase Flash Memory**
**Warning:** This will completely wipe everything off the microcontroller! It is very useful if your device is stuck in a boot loop or you want to start completely fresh.
```bash
./mcu_toolkit.py erase
```

## How to Manage (GitHub)

If you ever want to change the Python script in the future and save the updates to GitHub, you just run these commands from inside the project directory:

```bash
# Add all your changes
git add .

# Commit them with a message explaining what you did
git commit -m "Updated the script to do X"

# Push the updates to GitHub
git push origin master
```
