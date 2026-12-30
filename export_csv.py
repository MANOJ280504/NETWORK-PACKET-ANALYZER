
import sqlite3
import csv

def export_packets():
    connection = sqlite3.connect("packets.db")
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM packets ORDER BY id")
    packets = cursor.fetchall()

    if not packets:
        print("No packet records available to export.")
        connection.close()
        return

    headers = [
        "ID",
        "Timestamp",
        "Source IP",
        "Destination IP",
        "Protocol",
        "Source Port",
        "Destination Port",
        "Packet Size"
    ]

    with open("packet_report.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(headers)
        writer.writerows(packets)

    connection.close()

    print("CSV report generated successfully!")
    print("File name: packet_report.csv")
    print("Total records exported:", len(packets))

if __name__ == "__main__":
    export_packets()
