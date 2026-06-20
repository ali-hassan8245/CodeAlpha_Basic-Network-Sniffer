## How to Run (For New Users)

Follow these steps to run the Basic Network Sniffer on your system:

---

### 1. Install Python

Make sure Python 3 is installed on your computer.
Check by running:

```bash
python --version
```

---

### 2. Open Project Folder

Open Command Prompt or Terminal inside the project directory:

```bash
cd path\to\your\project-folder
```

Example:

```bash
cd C:\Users\YourName\Desktop\Basic-Network-Sniffer
```

---

### 3. Create Virtual Environment (Recommended)

```bash
python -m venv venv
```

Activate it:

**Windows:**

```bash
venv\Scripts\activate
```

---

### 4. Install Required Library

```bash
pip install -r requirements.txt
```

This installs Scapy.

---

### 5. Install Npcap (Important for Windows)

Download and install Npcap from:

https://npcap.com/#download

During installation, enable:

* “WinPcap API-compatible Mode”

Restart your PC after installation.

---

### 6. Run the Program

```bash
python main.py
```

---

### 7. Output

The program will:

* Start capturing live network packets
* Display IPs, protocols, ports, and payload
* Stop automatically after capturing packets
* Save data into:

```
captured_packets.csv
```

---

### Notes

* Run terminal as Administrator if permission error occurs
* Keep internet active to see live traffic
* This tool is for educational purposes only
