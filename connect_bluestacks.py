import subprocess
import argparse
import sys
import shutil

def is_adb_installed():
    return shutil.which("adb") is not None

def connect_adb(ip, port):
    address = f"{ip}:{port}"
    print(f"Attempting to connect to {address}...")
    try:
        result = subprocess.run(['adb', 'connect', address], capture_output=True, text=True, timeout=10)
        if "connected to" in result.stdout:
            print(f"Successfully connected to {address}")
            return True
        else:
            print(f"Failed to connect to {address}: {result.stdout.strip()}")
            return False
    except subprocess.TimeoutExpired:
        print(f"Connection to {address} timed out.")
        return False
    except Exception as e:
        print(f"An error occurred while connecting to {address}: {e}")
        return False

def main():
    if not is_adb_installed():
        print("Error: 'adb' executable not found in PATH.")
        print("Please install Android SDK Platform-Tools and ensure 'adb' is in your PATH.")
        sys.exit(1)

    parser = argparse.ArgumentParser(description="Connect ADB to BlueStacks instances.")
    parser.add_argument("--ip", default="127.0.0.1", help="IP address of the BlueStacks instance (default: 127.0.0.1)")
    parser.add_argument("--start-port", type=int, default=5555, help="Starting port range (default: 5555)")
    parser.add_argument("--end-port", type=int, default=5565, help="Ending port range (default: 5565)")
    parser.add_argument("--port", type=int, help="Connect to a specific port")

    args = parser.parse_args()

    if args.port:
        connect_adb(args.ip, args.port)
    else:
        print(f"Scanning ports {args.start_port} to {args.end_port} on {args.ip}...")
        connected_any = False
        for port in range(args.start_port, args.end_port + 1):
            if connect_adb(args.ip, port):
                connected_any = True

        if not connected_any:
            print("Could not connect to any ADB instances in the specified range.")
            print("Make sure 'ADB' is enabled in BlueStacks Settings -> Advanced.")

if __name__ == "__main__":
    main()
