#!/usr/bin/env python3
import subprocess
import argparse
import sys
import os

def run_cmd(cmd):
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        return result.stdout
    except subprocess.CalledProcessError as e:
        print(f"Error running command '{' '.join(cmd)}':")
        print(e.stderr)
        return None
    except FileNotFoundError:
        print(f"Error: Command '{cmd[0]}' not found. Is it installed and in your PATH?")
        return None

def detect_devices():
    print("=== Detecting Devices via PlatformIO ===")
    out = run_cmd(["pio", "device", "list"])
    if out:
        print(out)
    else:
        print("Could not get device list using pio. Make sure PlatformIO core is installed.")
        
    print("=== Checking ESP Devices via esptool ===")
    # esptool auto-detects ports if not specified
    out = run_cmd(["esptool.py", "flash_id"])
    if out:
        print(out)

def get_device_info(port):
    print(f"=== Getting Info for device on {port if port else 'auto-detected port'} ===")
    cmd = ["esptool.py"]
    if port:
        cmd.extend(["--port", port])
    cmd.append("flash_id")
    out = run_cmd(cmd)
    if out:
        print(out)
        
    cmd[-1] = "read_mac"
    out = run_cmd(cmd)
    if out:
        print(out)

def erase_flash(port):
    print(f"=== Erasing Flash on {port if port else 'auto-detected port'} ===")
    print("Warning: This will delete all data on the microcontroller.")
    confirm = input("Are you sure you want to proceed? (y/N): ")
    if confirm.lower() != 'y':
        print("Aborted.")
        return
        
    cmd = ["esptool.py"]
    if port:
        cmd.extend(["--port", port])
    cmd.append("erase_flash")
    out = run_cmd(cmd)
    if out:
        print(out)
        print("Erase successful.")

def test_device(port):
    print(f"=== Testing Device on {port if port else 'auto-detected port'} ===")
    cmd = ["esptool.py"]
    if port:
        cmd.extend(["--port", port])
    cmd.append("chip_id")
    out = run_cmd(cmd)
    if out:
        print(out)
        print("Test passed: Device is responsive and chip ID was read successfully.")

def main():
    parser = argparse.ArgumentParser(description="MCU Toolkit - Detect, Erase, Test ESP & other microcontrollers")
    parser.add_argument("action", choices=["detect", "info", "erase", "test"], help="Action to perform")
    parser.add_argument("--port", "-p", help="Serial port (e.g. /dev/ttyUSB0). If omitted, tools may auto-detect.", default=None)
    
    args = parser.parse_args()
    
    if args.action == "detect":
        detect_devices()
    elif args.action == "info":
        get_device_info(args.port)
    elif args.action == "erase":
        erase_flash(args.port)
    elif args.action == "test":
        test_device(args.port)

if __name__ == "__main__":
    main()
