
import sqlite3

DATABASE_NAME = "packets.db"


def create_database():

    connection = sqlite3.connect(DATABASE_NAME)

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS packets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            source_ip TEXT,
            destination_ip TEXT,
            protocol TEXT,
            source_port TEXT,
            destination_port TEXT,
            packet_size INTEGER
        )
    """)

    connection.commit()
    connection.close()

    print("Database created successfully!")


def save_packet(timestamp, source_ip, destination_ip,
                protocol, source_port, destination_port,
                packet_size):

    connection = sqlite3.connect(DATABASE_NAME)

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO packets (
            timestamp,
            source_ip,
            destination_ip,
            protocol,
            source_port,
            destination_port,
            packet_size
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        timestamp,
        source_ip,
        destination_ip,
        protocol,
        str(source_port),
        str(destination_port),
        packet_size
    ))

    connection.commit()
    connection.close()


if __name__ == "__main__":
    create_database()
