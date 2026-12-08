# Network Diagnostic Tool

A beginner-friendly command-line network diagnostic tool written in
Python. It uses Python's built-in `socket` module to display basic
network information and perform simple connectivity and DNS checks.

## Features

-   **Network Information** --- displays the computer's hostname and a
    resolved local IP address.
-   **Check Internet Connection** --- attempts a TCP connection to
    `1.1.1.1` on port `53` with a 3-second timeout.
-   **Check IP Connection** --- checks whether a TCP connection can be
    established to a user-provided IP address and port.
-   **DNS Lookup** --- resolves a domain name to an IPv4 address.
-   **Interactive Menu** --- lets the user select an operation from a
    command-line menu.

## Requirements

-   Python 3
-   No third-party packages are required.

## How to Run

1.  Clone or download this repository.

2.  Open a terminal in the project directory.

3.  Run:

    ``` bash
    python3 main.py
    ```

If your Python file has a different name, replace `main.py` with that
filename.

## Example

``` text
======== NETWORK DIAGNOSTIC TOOL ========

1. Network Information
2. Check Internet Connection
3. Check IP Connection
4. DNS Lookup
5. Exit
```

## Notes and Limitations

-   The internet check tests a TCP connection to `1.1.1.1:53`. It is a
    basic connectivity check, not a guarantee that every internet
    service is reachable.
-   The IP connection check uses TCP. A failed connection may mean the
    host is unreachable, the port is closed, a firewall is blocking the
    connection, or the service is not listening.
-   DNS Lookup uses `socket.gethostbyname()`, which returns an IPv4
    address.
-   Results depend on the current network, DNS configuration, firewall
    rules, and target host availability.

## What I Learned

This project is intended as a Python learning exercise and provides
practice with:

-   Functions and loops
-   User input and conditional statements
-   Exception handling (`try` / `except`)
-   The `socket` module
-   TCP connections and ports
-   Basic DNS resolution
-   Context managers (`with`)

## Project Status

Beginner learning project. Features may be improved as I continue
learning Python and networking.

## License

No license has been added yet.
