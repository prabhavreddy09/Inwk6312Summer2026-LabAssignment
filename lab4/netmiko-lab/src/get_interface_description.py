from netmiko import ConnectHandler

r1 = {
    "device_type": "cisco_ios",
    "ip": "192.168.1.101",
    "username": "student",
    "password": "Meilab123",
}

r2 = {
    "device_type": "cisco_ios",
    "ip": "192.168.1.102",
    "username": "student",
    "password": "Meilab123",
}

for device in (r1, r2):

    net_connect = ConnectHandler(**device)

    output = net_connect.send_command(
        "show interface description"
    )

    print(output)

    net_connect.disconnect()

r1 = {
    "device_type": "cisco_ios",
    "ip": "192.168.1.101",
    "username": "student",
    "password": "Meilab123",
}

r2 = {
    "device_type": "cisco_ios",
    "ip": "192.168.1.102",
    "username": "student",
    "password": "Meilab123",
}

for device in (r1, r2):

    net_connect = ConnectHandler(**device)

    output = net_connect.send_command(
        "show interface description"
    )

    print(output)

    net_connect.disconnect()
