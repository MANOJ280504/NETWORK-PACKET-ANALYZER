
import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox

def load_packets():
    for item in packet_table.get_children():
        packet_table.delete(item)

    try:
        connection = sqlite3.connect("packets.db")
        cursor = connection.cursor()

        cursor.execute("""
            SELECT id, timestamp, source_ip, destination_ip,
                   protocol, source_port, destination_port, packet_size
            FROM packets
            ORDER BY id DESC
        """)

        packets = cursor.fetchall()
        connection.close()

        for packet in packets:
            packet_table.insert("", tk.END, values=packet)

        status_label.config(
            text=f"Total packets displayed: {len(packets)}"
        )

    except sqlite3.Error as error:
        messagebox.showerror("Database Error", str(error))


root = tk.Tk()
root.title("Network Packet Analyzer")
root.geometry("1200x600")
root.configure(bg="#f0f0f0")

title_label = tk.Label(
    root,
    text="NETWORK PACKET ANALYZER",
    font=("Arial", 20, "bold"),
    bg="#f0f0f0"
)
title_label.pack(pady=15)

refresh_button = tk.Button(
    root,
    text="Refresh Packets",
    command=load_packets,
    font=("Arial", 11, "bold"),
    bg="#2196F3",
    fg="white"
)
refresh_button.pack(pady=10)

columns = (
    "ID", "Timestamp", "Source IP", "Destination IP",
    "Protocol", "Source Port", "Destination Port", "Packet Size"
)

packet_table = ttk.Treeview(
    root,
    columns=columns,
    show="headings"
)

for column in columns:
    packet_table.heading(column, text=column)
    packet_table.column(column, width=130, anchor="center")

packet_table.pack(
    fill=tk.BOTH,
    expand=True,
    padx=15,
    pady=10
)

status_label = tk.Label(
    root,
    text="Total packets displayed: 0",
    font=("Arial", 11),
    bg="#f0f0f0"
)
status_label.pack(pady=10)

load_packets()

root.mainloop()
