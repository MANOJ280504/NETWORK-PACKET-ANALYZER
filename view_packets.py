
import sqlite3

def view_packets():

    connection = sqlite3.connect("packets.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM packets
        ORDER BY id DESC
        LIMIT 100
    """)

    packets = cursor.fetchall()

    print("\n========== PACKET HISTORY ==========")

    if not packets:
        print("No packets found in database.")

    for packet in packets:

        print("\nPacket ID:", packet[0])
        print("Timestamp:", packet[1])
        print("Source IP:", packet[2])
        print("Destination IP:", packet[3])
        print("Protocol:", packet[4])
        print("Source Port:", packet[5])
        print("Destination Port:", packet[6])
        print("Packet Size:", packet[7], "bytes")

    print("\nTotal packets displayed:", len(packets))

    connection.close()


if __name__ == "__main__":
    view_packets()
