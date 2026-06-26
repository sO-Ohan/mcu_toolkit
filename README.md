# MCU Toolkit

A versatile toolkit for managing microcontrollers, specifically tailored for ESP-based devices, using `esptool` and `pio` (PlatformIO).

## Features
- **Detect**: Automatically detects connected devices and prints their information.
- **Info**: Retrieves detailed hardware information (Flash ID, MAC address).
- **Erase**: Erases the flash on the microcontroller completely.
- **Test**: Basic connectivity test reading the chip ID to ensure the device is responsive.

## Requirements
- Python 3
- PlatformIO (`pio`)
- `esptool`

Install dependencies using:
```bash
pip install -r requirements.txt
```

## Usage
Make the script executable:
```bash
chmod +x mcu_toolkit.py
```

Run the script:
```bash
./mcu_toolkit.py <action> [--port PORT]
```

### Actions:
- `detect`: List connected devices via PlatformIO and try auto-detecting via esptool.
- `info`: Get detailed information about a connected ESP device.
- `erase`: Erase the flash memory of the ESP device.
- `test`: Perform a basic connectivity test.

### Examples:
Detect connected devices:
```bash
./mcu_toolkit.py detect
```

Erase flash on auto-detected port:
```bash
./mcu_toolkit.py erase
```

Get info on a specific port:
```bash
./mcu_toolkit.py info -p /dev/ttyUSB0
```
