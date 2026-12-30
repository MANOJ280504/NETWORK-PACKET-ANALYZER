
from scapy.all import sniff, IP, TCP, UDP, ICMP
from datetime import datetime
from database import create_database, save_packet

packet_count = 0


def analyze_packet(packet):
    global packet_count

    if IP in packet:
        packet_count += 1

        source_ip = packet[IP].src
        destination_ip = packet[IP].dst
        packet_size = len(packet)

        timestamp = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        protocol = "OTHER"
        source_port = "-"
        destination_port = "-"

        if TCP in packet:
            protocol = "TCP"
            source_port = packet[TCP].sport
            destination_port = packet[TCP].dport

        elif UDP in packet:
            protocol = "UDP"
            source_port = packet[UDP].sport
            destination_port = packet[UDP].dport

        elif ICMP in packet:
            protocol = "ICMP"

        # Save packet information in database
        save_packet(
            timestamp,
            source_ip,
            destination_ip,
            protocol,
            source_port,
            destination_port,
            packet_size
        )

        # Display packet information
        print("\n========== PACKET ==========")
        print("Packet Number:", packet_count)
        print("Time:", timestamp)
        print("Source IP:", source_ip)
        print("Destination IP:", destination_ip)
        print("Protocol:", protocol)
        print("Source Port:", source_port)
        print("Destination Port:", destination_port)
        print("Packet Size:", packet_size, "bytes")
        print("============================")


def start_capture():

    print("================================")
    print("     NETWORK PACKET ANALYZER")
    print("================================")

    create_database()

    print("Database connected successfully!")
    print("Starting packet capture...")
    print("Capturing 50 packets.")
    print("Press Ctrl+C to stop.")

    sniff(
        filter="ip",
        prn=analyze_packet,
        store=False,
        count=50
    )


if __name__ == "__main__":
    start_capture()
