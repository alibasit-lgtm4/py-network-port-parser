import socket

def check_port(host, port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1.0)
    result = s.connect_ex((host, port))
    s.close()
    return result == 0

if __name__ == "__main__":
    print("Port 80 status on google.com:", check_port("google.com", 80))
