# Basic Network Sniffer
# Educational Purpose

from scapy.all import sniff, IP, TCP, UDP, Raw
from collections import Counter
import csv


protocol_count = Counter()
captured_packets = []


def get_protocol(packet):

    if TCP in packet:
        return "TCP"

    elif UDP in packet:
        return "UDP"

    else:
        return "Other"



def analyze_packet(packet):

    if IP in packet:

        source_ip = packet[IP].src
        destination_ip = packet[IP].dst

        protocol = get_protocol(packet)

        protocol_count[protocol] += 1


        source_port = "-"
        destination_port = "-"


        if TCP in packet:

            source_port = packet[TCP].sport
            destination_port = packet[TCP].dport


        elif UDP in packet:

            source_port = packet[UDP].sport
            destination_port = packet[UDP].dport



        payload = "No Payload"


        if Raw in packet:

            try:
                payload = packet[Raw].load.decode(
                    errors="ignore"
                )

            except:
                payload = "Binary Data"



        print("\n-------------------------")

        print(f"Source IP      : {source_ip}")

        print(f"Destination IP : {destination_ip}")

        print(f"Protocol       : {protocol}")

        print(f"Source Port    : {source_port}")

        print(f"Destination Port: {destination_port}")

        print(f"Payload        : {payload[:100]}")



        captured_packets.append(
            [
                source_ip,
                destination_ip,
                protocol,
                source_port,
                destination_port,
                payload[:100]
            ]
        )



def start_sniffer():

    print("Starting Network Sniffer...")

    sniff(
        prn=analyze_packet,
        count=20,
        store=False
    )



def save_to_csv():

    with open(
        "captured_packets.csv",
        "w",
        newline=""
    ) as file:


        writer = csv.writer(file)


        writer.writerow(
            [
                "Source IP",
                "Destination IP",
                "Protocol",
                "Source Port",
                "Destination Port",
                "Payload"
            ]
        )


        writer.writerows(captured_packets)



    print("\nPackets saved successfully!")



start_sniffer()


print("\nProtocol Summary:")

for protocol,count in protocol_count.items():

    print(
        protocol,
        ":",
        count
    )


save_to_csv()