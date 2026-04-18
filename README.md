# clash-of-clans-bot

## ADB Connection to BlueStacks

This project includes a script to help you connect ADB to your BlueStacks instances.

### Prerequisites

- [BlueStacks](https://www.bluestacks.com/) installed and running.
- ADB enabled in BlueStacks:
    - Open BlueStacks Settings.
    - Go to **Advanced**.
    - Toggle on **Android Debug Bridge (ADB)**.
- ADB platform tools installed on your system.

### Usage

Run the connection script:

```bash
python3 connect_bluestacks.py
```

By default, it scans ports 5555 to 5565 on `127.0.0.1`.

#### Customization

You can specify a custom IP, port, or port range:

```bash
# Connect to a specific port
python3 connect_bluestacks.py --port 5555

# Specify a port range
python3 connect_bluestacks.py --start-port 5555 --end-port 5575

# Specify a different IP
python3 connect_bluestacks.py --ip 192.168.1.100
```