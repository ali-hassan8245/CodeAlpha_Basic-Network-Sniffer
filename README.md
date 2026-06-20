# Basic Network Sniffer

## Overview

The **Basic Network Sniffer** is a Python-based tool designed to capture and analyze network traffic packets in real-time. This project helps in understanding how data travels through a network and provides basic information about different network protocols.

The sniffer captures packets, extracts important details such as source and destination IP addresses, protocols, ports, and payload information. It is developed for educational purposes to understand the fundamentals of networking and packet analysis.

---

## Features

* Capture live network traffic packets
* Analyze packet structure and information
* Display source and destination IP addresses
* Identify network protocols (TCP, UDP, Other)
* Show source and destination ports
* Extract and display packet payload data
* Count captured protocols
* Export captured packet information into a CSV file

---

## Technologies Used

* Python 3
* Scapy Library
* CSV Module

---

## Installation

### Prerequisites

Make sure Python 3 is installed on your system.

Check Python version:

```bash
python --version
```

---

### Install Dependencies

Install the required library:

```bash
pip install -r requirements.txt
```

The `requirements.txt` file contains:

```
scapy
```

---

## Usage

Run the program:

```bash
python main.py
```

The program will start capturing network packets and display information such as:

* Source IP
* Destination IP
* Protocol type
* Source port
* Destination port
* Payload data

Example output:

```
-------------------------

Source IP       : 192.168.1.10

Destination IP  : 142.250.183.14

Protocol        : TCP

Source Port     : 52345

Destination Port: 443

Payload         : Example Data
```

After capturing packets, the program creates:

```
captured_packets.csv
```

This file contains all captured packet details for further analysis.

---

## Project Structure

```
Basic-Network-Sniffer/

│
├── main.py
├── requirements.txt
├── captured_packets.csv
└── README.md
```

---

## How It Works

1. The program starts packet capturing using the Scapy library.
2. Each captured packet is analyzed.
3. The program extracts:

   * IP addresses
   * Protocol information
   * Port numbers
   * Payload data
4. The collected information is displayed on the screen.
5. Packet records are saved into a CSV file.

---

## Learning Objectives

This project helps to understand:

* How network packets flow between devices
* Basic network protocols
* Packet structure and analysis
* The role of IP addresses and ports
* Fundamentals of network monitoring

---

## Limitations

* Designed only for educational and testing purposes
* Requires administrator/root privileges on some systems
* Does not provide advanced packet analysis like professional tools such as Wireshark

---

## License

This project is created for educational purposes.

```
```
