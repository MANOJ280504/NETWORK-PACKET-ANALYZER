
import sqlite3
import matplotlib.pyplot as plt

def analyze_traffic():
    connection = sqlite3.connect("packets.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT protocol, COUNT(*)
        FROM packets
        GROUP BY protocol
    """)

    protocol_data = cursor.fetchall()

    cursor.execute("""
        SELECT packet_size
        FROM packets
    """)

    packet_sizes = [row[0] for row in cursor.fetchall()]

    connection.close()

    if not protocol_data:
        print("No packet data available.")
        return

    protocols = [row[0] for row in protocol_data]
    counts = [row[1] for row in protocol_data]

    print("\n===== NETWORK TRAFFIC REPORT =====")
    for protocol, count in protocol_data:
        print(protocol, ":", count, "packets")

    if packet_sizes:
        print("Total packets:", len(packet_sizes))
        print("Average packet size:", round(
            sum(packet_sizes) / len(packet_sizes), 2
        ), "bytes")
        print("Largest packet:", max(packet_sizes), "bytes")
        print("Smallest packet:", min(packet_sizes), "bytes")

    plt.figure(figsize=(8, 5))
    plt.pie(
        counts,
        labels=protocols,
        autopct="%1.1f%%",
        startangle=90
    )
    plt.title("Network Protocol Distribution")
    plt.show()

    plt.figure(figsize=(8, 5))
    plt.bar(protocols, counts)
    plt.title("Packets by Protocol")
    plt.xlabel("Protocol")
    plt.ylabel("Number of Packets")
    plt.show()


if __name__ == "__main__":
    analyze_traffic()
