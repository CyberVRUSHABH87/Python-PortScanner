import socket


def port_scan(target, port_range):
    print(f"Scanning target: {target}")

    for port in range(port_range[0], port_range[1] + 1):
        # Create a TCP socket
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

        # Set a timeout (1 second is usually plenty for local/fast networks)
        s.settimeout(1)

        # attempt to connect to the port
        result = s.connect_ex((target, port))

        if result == 0:
            print(f"Port {port}: OPEN")

        s.close()


# Example: Scan ports 75 to 85 on a local machine or public test server
target_ip = "127.0.0.1"
port_scan(target_ip, (75, 85))