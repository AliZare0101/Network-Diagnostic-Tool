::: {align="center"}
# Network Diagnostic Tool

A lightweight command-line network troubleshooting utility built with
Python.

![Network Diagnostic Tool](network-diagnostic-banner.png)
:::

## About

Network Diagnostic Tool brings several basic network diagnostic checks
together in one command-line application. It is designed as a
beginner-friendly Python project for learning network programming and
troubleshooting concepts.

## Features

-   **Network Information** --- displays the local hostname and IP
    address.
-   **Internet Connection Check** --- tests connectivity to an external
    host.
-   **IP Connection Check** --- checks whether a connection can be
    established to a given IP address and port.
-   **DNS Lookup** --- resolves a domain name to an IP address.
-   **Ping Test** --- checks whether a host responds to ping requests.
-   **Port Scanner** --- checks the connection status of a specified
    port.
-   **Multiple Port Scanner** --- checks a predefined list of ports.

## Technologies

-   Python 3
-   `socket` --- hostname lookup, DNS resolution, and TCP connection
    checks.
-   `subprocess` --- runs the system `ping` command.

All modules used by the project are part of Python's standard library.

## Requirements

-   Python 3
-   A terminal
-   Network access for live connectivity checks

## Run the project

1.  Download or clone this repository.
2.  Open a terminal in the project directory.
3.  Run:

``` bash
python3 main.py
```

4.  Select an option from the menu and follow the prompts.

## Notes

-   The ping option uses the Linux-style `ping -c 4` command.
-   A failed connection attempt does not always prove that a port is
    closed; a firewall, timeout, or unreachable host may also cause
    failure.
-   Port checks should only be performed on systems and networks you own
    or have explicit permission to test.

## Purpose

This project was created for Python practice and learning basic network
diagnostics. It can be extended with additional checks and improved
error handling over time.
