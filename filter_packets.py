
import sqlite3


def filter_packets():

    connection = sqlite3.connect("packets.db")
    cursor = connection.cursor()

    print("\n===== PACKET FILTERING SYSTEM =====")

    print("1. Search by Source IP")
    print("2. Search by Destination IP")
    print("3. Search by Protocol")
    print("4. Search by Minimum Packet Size")

    choice = input("\nEnter your choice: ").strip()

    if choice == "1":

        ip = input("Enter Source IP: ").strip()

        cursor.execute(
            "SELECT * FROM packets WHERE source_ip = ?",
            (ip,)
        )

    elif choice == "2":

        ip = input("Enter Destination IP: ").strip()

        cursor.execute(
            "SELECT * FROM packets WHERE destination_ip = ?",
            (ip,)
        )

    elif choice == "3":

        protocol = input("Enter Protocol (TCP/UDP/ICMP): ").strip().upper()

        cursor.execute(
            "SELECT * FROM packets WHERE protocol = ?",
            (protocol,)
        )

    elif choice == "4":

        size = input("Enter minimum packet size: ").strip()

        try:
            size = int(size)
            cursor.execute(
                "SELECT * FROM packets WHERE packet_size >= ?",
                (size,)
            )
        except ValueError:
            print("Please enter a valid number.")
            connection.close()
            return

    else:
        print("Invalid choice!")
        connection.close()
        return

    results = cursor.fetchall()

    print("\n===== FILTERED PACKETS =====")

    if not results:
        print("No matching packets found.")

    for packet in results:

        print("\nPacket ID:", packet[0])
        print("Time:", packet[1])
        print("Source IP:", packet[2])
        print("Destination IP:", packet[3])
        print("Protocol:", packet[4])
        print("Source Port:", packet[5])
        print("Destination Port:", packet[6])
        print("Packet Size:", packet[7], "bytes")

    print("\nTotal matching packets:", len(results))

    connection.close()


if __name__ == "__main__":
    filter_packets()
