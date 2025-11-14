devices = {
    "light": {"status": "OFF"},
    "fan": {"status": "OFF"},
    "ac": {"status": "OFF", "temperature": 24}
}


def show_menu():
    print("\n===== SMART HOME AUTOMATION SYSTEM =====")
    print("1. View Devices")
    print("2. Turn Device ON")
    print("3. Turn Device OFF")
    print("4. Set AC Temperature")
    print("5. Add New Device")
    print("6. Remove Device")
    print("7. Exit")


def view_devices():
    print("\n----- DEVICE STATUS -----")
    for device, info in devices.items():
        if device == "ac":
            print(
                f"{device.title()}: {info['status']} (Temp: {info['temperature']}°C)")
        else:
            print(f"{device.title()}: {info['status']}")


def turn_on():
    name = input("Enter device name to turn ON: ").lower()
    if name in devices:
        devices[name]["status"] = "ON"
        print(f"{name.title()} turned ON.")
    else:
        print("Device not found.")


def turn_off():
    name = input("Enter device name to turn OFF: ").lower()
    if name in devices:
        devices[name]["status"] = "OFF"
        print(f"{name.title()} turned OFF.")
    else:
        print("Device not found.")


def set_ac_temp():
    if "ac" not in devices:
        print("AC is not available.")
        return
    temp = int(input("Enter new AC temperature: "))
    devices["ac"]["temperature"] = temp
    print(f"AC temperature set to {temp}°C.")


def add_device():
    new_device = input("Enter new device name: ").lower()
    if new_device in devices:
        print("Device already exists.")
    else:
        devices[new_device] = {"status": "OFF"}
        print(f"{new_device.title()} added successfully.")


def remove_device():
    name = input("Enter device name to remove: ").lower()
    if name in devices:
        del devices[name]
        print(f"{name.title()} removed.")
    else:
        print("Device not found.")


# Main Program Loop
while True:
    show_menu()
    choice = input("Enter choice: ")

    if choice == "1":
        view_devices()
    elif choice == "2":
        turn_on()
    elif choice == "3":
        turn_off()
    elif choice == "4":
        set_ac_temp()
    elif choice == "5":
        add_device()
    elif choice == "6":
        remove_device()
    elif choice == "7":
        print("Exiting Smart Home System...")
        break
    else:
        print("Invalid choice. Please try again.")
