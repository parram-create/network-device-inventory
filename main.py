
# Program: Network Device Inventory
# Description: Register, view, and save network devices.
# Author: Manuel Parra
# Date: December 1, 2026
# References:
# Jim Bailey - CS161P Python Programming Textbook
# Brad Miller and David Ranum -
# How to Think Like a Computer Scientist

def valid_ip(ip):
    """Check the format of an IPv4 address."""
    parts = ip.split(".")
    return (len(parts) == 4 and
            all(p.isdigit() and 0 <= int(p) <= 255 for p in parts))


def add_device(inventory):
    """Add a device to the inventory."""
    name = input("Device name: ").strip()
    if not name:
        print("Error: Name cannot be empty.")
        return

    ip = input("IP address: ").strip()
    if not valid_ip(ip):
        print("Error: Invalid IP address.")
        return

    device_type = input("Device type: ").strip()
    if not device_type:
        print("Error: Device type cannot be empty.")
        return

    inventory.append([name, ip, device_type])
    print("Device added successfully!")


def view_inventory(inventory):
    """Display registered devices."""
    if not inventory:
        print("The inventory is empty.")
        return

    for number, device in enumerate(inventory, 1):
        print(f"{number}. {device[0]} | IP: {device[1]} | Type: {device[2]}")


def save_inventory(inventory):
    """Save the inventory to a text file."""
    try:
        with open("inventory.txt", "w") as file:
            for device in inventory:
                file.write(",".join(device) + "\n")
        print("Inventory saved successfully!")
    except OSError as error:
        print(f"Error: {error}")


def main():
    """Display the menu and process user choices."""
    inventory = []

    while True:
        print("\n--- NETWORK DEVICE INVENTORY ---")
        print("1. Add Device")
        print("2. View Inventory")
        print("3. Save Inventory")
        print("4. Exit")

        choice = input("Select an option: ").strip()

        if choice == "1":
            add_device(inventory)
        elif choice == "2":
            view_inventory(inventory)
        elif choice == "3":
            save_inventory(inventory)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Choose 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
