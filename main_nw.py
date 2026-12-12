import socket
import subprocess


#نمایش منو
def show_menu():
    print("\n\n======== NETWORK DIAGNOSTIC TOOL ========\n")
    print("1. Network Information\n2. Check Internet Connection\n3. Check IP Connection\n4. DNS Lookup\n5. Ping Test\n6. Port Scanner\n7. Multiple Port Scanner\n8. Exit")


#اطلاعات شبکه
def network_inf():
    print("\n====== NETWORK INFORMATION ======")
    hostname = socket.gethostname()
    print(f">>Hostname: {hostname}")

    ip_address = socket.gethostbyname(hostname)
    print(f">>Local IP: {ip_address}")




#بررسی اتصال اینترنت
def check_internet_connect():    

    try:
        with socket.create_connection(("1.1.1.1",53),timeout=3) as check:
            print(f"\ninternet connection is availabel.")
    except OSError:
        print(">. Internet connection failed")




#بررسی اتصال ip
def check_ip_connect():
    print("\n====== CHECK IP CONNECTED ======")

    ip = input("Enter IP Address: ")
    
    try:
        port = int(input("Enter port: "))
        with socket.create_connection((ip,port), timeout=3) as check:
            print(">.Connection successfuly!")
    except ValueError:
        print("Invalied port! please enter a number.")

    except OSError:
        print("Connection failed!")





#DNS جستجوی
def lookup_dns():
    print("\n====== LOOKUP DNS ======")

    link = input("Enter your link: ")

    try:
        link_dns = socket.gethostbyname(link)
        print(f"IP Address: {link_dns}")
    except socket.gaierror:
        print("DNS lookup failed! Domain not found!")






#ping تست
def ping_test():
    print("\n====== PING TEST ======")

    ip_domain = input("Etner IP or Domain web: ")

    result = subprocess.run(["ping",'-c','4',ip_domain],capture_output=True,text=True)

    if result.returncode == 0:
        print("\nHost is reachable.")
        print(result.stdout)
    else:
        print("\nHost did not response!")






#port scanner
def port_scanner():
    print("====== PORT SCANNER ======")

    ip_user = input("Enter IP Address: ")
    port_user = int(input("Enter your Port: "))

    try:
        with socket.create_connection((ip_user,port_user), timeout=3):
            print(">. Poert OPEN.")
    except OSError:
        print(">. Port CLOSED.")





#بررسی چند پورت مشخص به‌صورت پشت‌سرهم
def m_port_scanner():
    print("====== MULTIPLE PORT SCANNER ======")

    ip_user = input("Scanner: ")

    ports = [21,22,80,443,3360]

    for port in ports:

        try:
            with socket.create_connection((ip_user,port),timeout=3):
                print(f"Cheking Port {port}: Open.")
        except OSError:
            print(f"Cheking Port {port}: Closed.")



while True:

    show_menu()
    try:
        choice = int(input("\nEnter your choice: "))
    except ValueError:
        print("Invalied choice -- Please Enter number")
        continue


    if choice == 1:
        network_inf()
    elif choice == 2:
        check_internet_connect()
    elif choice == 3:
        check_ip_connect()
    elif choice == 4:
        lookup_dns()
    elif choice == 5:
        ping_test()
    elif choice == 6:
        port_scanner()
    elif choice == 7:
        m_port_scanner()
    elif choice == 8:
        print("Good Bye!")
        break
    else:
        print("Invalied choice!")




