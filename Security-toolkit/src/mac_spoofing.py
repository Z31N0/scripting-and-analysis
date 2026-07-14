#!/usr/bin/env python3
import subprocess
import platform
import re
import winreg
import time
import random
from itertools import islice, chain
from typing import Optional, List, Dict

MAC_REGEX = re.compile(r'^([0-9A-Fa-f]{2}[:-]){5}([0-9A-Fa-f]{2})$')

def main():
    print("Getting current MAC address...")
    current_mac = get_mac_address() # Get the current MAC address
    print(f"Current MAC address: {current_mac}")

    #interface = get_active_interface()
    interfaces = get_interfaces_with_mac()
    selected = show_interface_menu(interfaces)
    if selected:
        print(f"Selected: {selected['name']}")
        print(f"MAC: {selected['mac']}")

    new_mac = input("\nEnter new MAC (leave blank for random): ").strip() # Example new MAC address
    if not new_mac:
        new_mac = generate_random_mac()
        print(f"Generated MAC: {new_mac}")
    print("Changing MAC address...")
    change_mac(selected['name'], new_mac)  # Change the MAC address

    # You can restore the original MAC address after some time
    if input("\nRestore original MAC? (y/n): ").lower() == "y":
        print(f"Restoring MAC address to {current_mac}")
        restore_mac(selected['name'], current_mac)  # Restore the original MAC address

def get_os():
    """Return the operating system type."""
    system = platform.system().lower()
    if "darwin" in system:
        return "macos"
    return system

def is_valid_mac(mac):
    """Check if the MAC address is valid and doesn't start with "00" or "0A"."""
    return bool(MAC_REGEX.match(mac)) and not mac.upper().startswith(("00", "0A"))

def get_mac_address_windows():
    """Get the MAC address on Windows."""
    output = subprocess.check_output('wmic nic where "NetEnabled=true" get MACAddress', shell=True).decode()
    lines = [line.strip() for line in output.splitlines() if line.strip() and "MACAddress" not in line]
    for mac in lines:
        if is_valid_mac(mac):
            return mac
    return None

def get_mac_address_linux():
    """Get the MAC address on Linux."""
    output = subprocess.check_output("ip link", shell=True).decode()
    for line in output.splitlines():
        line = line.strip()
        if "link/ether" in line:
            mac = line.split()[1]
            if is_valid_mac(mac):
                return mac
    return None

def get_mac_address_macos():
    """Get the MAC address on macOS."""
    output = subprocess.check_output("ifconfig", shell=True).decode()
    for line in output.splitlines():
        line = line.strip()
        if "ether" in line:
            mac = line.split()[1]
            if is_valid_mac(mac):
                return mac
    return None

def get_mac_address():
    """Get the MAC address based on the OS."""
    os_type = get_os()

    try:
        if os_type == "windows":
            return get_mac_address_windows()
        elif os_type == "linux":
            return get_mac_address_linux()
        elif os_type == "macos":
            return get_mac_address_macos()
        else:
            return "OS not supported"
    except Exception as e:
        return f"Error getting MAC address: {e}"

def change_mac(interface, new_mac):
    os_type = get_os()

    try:
        if os_type == "windows":
            change_mac_windows(interface, new_mac)
        elif os_type == "linux":
            change_mac_linux(interface, new_mac)
        elif os_type == "macos":
            change_mac_macos(interface, new_mac)
        else:
            print(f"OS {os_type} is not supported for MAC address change.")
    except Exception as e:
        print(f"Error changing MAC address: {e}")

def restore_mac(interface, original_mac):
    """Restore the original MAC address to the interface."""
    os_type = get_os()

    try:
        if os_type == "windows":
            change_mac_windows(interface, original_mac)
        elif os_type == "linux":
            change_mac_linux(interface, original_mac)
        elif os_type == "macos":
            change_mac_macos(interface, original_mac)
        else:
            print(f"OS {os_type} is not supported for MAC address restore.")
    except Exception as e:
        print(f"Error restoring MAC address: {e}")

def change_mac_windows(interface, new_mac):
    try:
        # Get the registry path for network adapters
        reg_path = r"SYSTEM\CurrentControlSet\Control\Class\{4d36e972-e325-11ce-bfc1-08002be10318}"

        with winreg.ConnectRegistry(None, winreg.HKEY_LOCAL_MACHINE) as hklm:
            with winreg.OpenKey(hklm, reg_path) as key:
                for i in islice(range(1000), 1000):  # Limit to 1000 subkeys
                    try:
                        subkey_name = winreg.EnumKey(key, i)
                        with winreg.OpenKey(key, subkey_name, 0, winreg.KEY_ALL_ACCESS) as subkey:
                            try:
                                name, _ = winreg.QueryValueEx(subkey, "NetCfgInstanceId")
                                # Match against interface if needed
                                winreg.SetValueEx(subkey, "NetworkAddress", 0, winreg.REG_SZ, new_mac.replace(":", ""))
                            except FileNotFoundError:
                                continue
                    except OSError:
                        break

        # Disable and enable the interface
        subprocess.call(['wmic', 'path', 'win32_networkadapter', 'where', f"NetConnectionID='{interface}'", 'call', 'disable'])
        time.sleep(2)
        subprocess.call(['wmic', 'path', 'win32_networkadapter', 'where', f"NetConnectionID='{interface}'", 'call', 'enable'])

        print(f"MAC address of {interface} changed to {new_mac}.")
    except Exception as e:
        print(f"Error changing MAC address on Windows: {e}")

def change_mac_linux(interface, new_mac):
    """Change the MAC address on Linux."""
    try:
        subprocess.check_call(['sudo', 'ip', 'link', 'set', 'dev', interface, 'down'])
        subprocess.check_call(['sudo', 'ip', 'link', 'set', 'dev', interface, 'address', new_mac])
        subprocess.check_call(['sudo', 'ip', 'link', 'set', 'dev', interface, 'up'])
        print(f"MAC address of {interface} changed to {new_mac}.")
    except subprocess.CalledProcessError as e:
        print(f"Error changing MAC address on Linux: {e}")

def change_mac_macos(interface, new_mac):
    """Change the MAC address on macOS."""
    try:
        subprocess.check_call(['sudo', 'ifconfig', interface, 'ether', new_mac])
        print(f"MAC address of {interface} changed to {new_mac}.")
    except subprocess.CalledProcessError as e:
        print(f"Error changing MAC address on macOS: {e}")

def get_active_interface():
    os_type = get_os()

    if os_type == "windows":
        return get_active_interface_windows()
    elif os_type == "linux":
        return get_active_interface_linux()
    elif os_type == "macos":
        return get_active_interface_macos()
    else:
        return None

def get_active_interface_windows():
    try:
        output = subprocess.check_output("wmic nic where (NetEnabled=true) get Name,NetConnectionID", shell=True).decode()
        lines = output.strip().splitlines()
        for line in lines[1:]:
            parts = line.strip().split()
            if len(parts) >= 2:
                return parts[-1]  # Return NetConnectionID (like "Ethernet")
        return None
    except Exception as e:
        print(f"Error finding interface on Windows: {e}")
        return None

def get_active_interface_linux():
    try:
        output = subprocess.check_output("ip -o link show up", shell=True).decode()
        for line in output.splitlines():
            match = re.match(r"\d+: (\w+):.*state UP", line)
            if match:
                iface = match.group(1)
                if not iface.startswith(("lo", "vir", "docker", "br-", "veth", "vm")):
                    return iface
        return None
    except Exception as e:
        print(f"Error finding interface on Linux: {e}")
        return None

def get_active_interface_macos():
    try:
        output = subprocess.check_output("ifconfig", shell=True).decode()
        interfaces = output.split("\n\n")
        for iface_block in interfaces:
            if "status: active" in iface_block and "ether" in iface_block:
                match = re.match(r"^(\w+):", iface_block.strip())
                if match:
                    iface = match.group(1)
                    if not iface.startswith(("lo", "gif", "stf", "bridge")):
                        return iface
        return None
    except Exception as e:
        print(f"Error finding interface on macOS: {e}")
        return None

def generate_random_mac():
    """
    Generates a random MAC address that:
    - Is locally administered (starts with `02:`).
    - Avoids multicast (first byte's LSB = 0).
    - Uses valid hex notation (XX:XX:XX:XX:XX:XX).
    """
    # First byte: 02 (locally administered, unicast)
    # Remaining 5 bytes: Random
    mac_bytes = [
        0x02,                      # Locally administered, unicast
        random.randint(0x00, 0xff), # Random
        random.randint(0x00, 0xff),
        random.randint(0x00, 0xff),
        random.randint(0x00, 0xff),
        random.randint(0x00, 0xff)
    ]
    # Format as XX:XX:XX:XX:XX:XX
    return ":".join(f"{byte:02x}" for byte in mac_bytes)

def get_interfaces_with_mac() -> List[Dict[str, str]]:
    """Get all network interfaces with their MAC addresses."""
    os_type = get_os()
    interfaces = []

    if os_type == "windows":
        try:
            output = subprocess.check_output(
                "wmic nic get NetConnectionID,MACAddress,NetEnabled /format:list",
                shell=True
            ).decode()

            current = {}
            for line in output.splitlines():
                line = line.strip()
                if "NetConnectionID=" in line:
                    current['name'] = line.split("=")[1]
                elif "MACAddress=" in line:
                    current['mac'] = line.split("=")[1].replace("-", ":")
                elif "NetEnabled=" in line:
                    if line.split("=")[1] == "TRUE":
                        interfaces.append(current)
                    current = {}
        except Exception as e:
            print(f"Error getting Windows interfaces: {e}")

    elif os_type == "linux":
        try:
            output = subprocess.check_output("ip -o link show", shell=True).decode()
            for line in output.splitlines():
                if "link/ether" in line:
                    parts = line.split()
                    iface = parts[1].rstrip(':')
                    mac = parts[2]
                    if not iface.startswith(("lo", "vir", "docker")):
                        interfaces.append({
                            'name': iface,
                            'mac': mac
                        })
        except Exception as e:
            print(f"Error getting Linux interfaces: {e}")

    elif os_type == "macos":

        try:

            output = subprocess.check_output("ifconfig", shell=True).decode()

            blocks = output.split("\n\n")

            lines = chain.from_iterable(block.splitlines() for block in blocks if "ether" in block)

            current_iface = None

            current_mac = None

            for line in lines:

                if ":" in line and not line.startswith('\t'):
                    current_iface = line.split(":")[0]

                if "ether" in line:
                    current_mac = line.split()[1]

                if current_iface and current_mac:

                    if not current_iface.startswith(("lo", "bridge")):
                        interfaces.append({

                            'name': current_iface,

                            'mac': current_mac

                        })

                    current_iface, current_mac = None, None

        except Exception as e:

            print(f"Error getting macOS interfaces: {e}")

    return interfaces

def show_interface_menu(interfaces: List[Dict[str, str]]) -> Optional[Dict[str, str]]:
    """Display a menu to select network interface."""
    print("\nAvailable Network Interfaces:")
    print("-" * 40)
    print(f"{'#':<3} | {'Interface':<20} | {'MAC Address':<17} | {'Status'}")
    print("-" * 40)

    for i, iface in enumerate(interfaces, 1):
        status = "Connected" if iface.get('mac') else "Disconnected"
        print(f"{i:<3} | {iface['name'][:20]:<20} | {iface.get('mac', 'N/A'):<17} | {status}")

    print("-" * 40)

    while True:
        try:
            choice = input("\nSelect an interface (1-{} or 0 to exit): ".format(len(interfaces)))
            if choice == "0":
                return None

            index = int(choice) - 1
            if 0 <= index < len(interfaces):
                return interfaces[index]

            print("Invalid selection. Please try again.")
        except ValueError:
            print("Please enter a valid number.")

def get_mac_address_by_interface(interface: str) -> Optional[str]:
    """Get MAC address for a specific interface."""
    os_type = get_os()

    try:
        if os_type == "windows":
            output = subprocess.check_output(
                f'wmic nic where "NetConnectionID=\'{interface}\'" get MACAddress',
                shell=True
            ).decode()
            for line in output.splitlines():
                mac = line.strip()
                if is_valid_mac(mac):
                    return mac.replace("-", ":")

        elif os_type == "linux":
            output = subprocess.check_output(
                f"cat /sys/class/net/{interface}/address",
                shell=True
            ).decode().strip()
            if is_valid_mac(output):
                return output

        elif os_type == "macos":
            output = subprocess.check_output(
                f"ifconfig {interface} | grep ether",
                shell=True
            ).decode().strip()
            if output:
                mac = output.split()[1]
                if is_valid_mac(mac):
                    return mac

    except Exception as e:
        print(f"Error getting MAC for {interface}: {e}")

    return None

if __name__ == "__main__":
    main()
