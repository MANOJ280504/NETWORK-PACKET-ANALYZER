\# Network Packet Analyzer Using Python



\## About the Project



The Network Packet Analyzer is a Python-based application developed as part of my MCA final-year project. The main purpose of this project is to capture and examine network packets and understand how data travels across a network.



While working on this project, I wanted to build something that would help me understand basic network communication through practical implementation rather than only studying the concepts theoretically.



The application captures IP packets, identifies their protocols, displays important packet information, and stores the captured records in an SQLite database. It also provides a simple graphical interface to view packet history and generate basic network traffic charts.



\## Features



\- Captures IP packets from an authorized network interface.

\- Identifies TCP, UDP, ICMP and other IP traffic.

\- Displays source IP and destination IP addresses.

\- Extracts source and destination port information where available.

\- Records packet size and capture timestamp.

\- Stores packet information in an SQLite database.

\- Allows users to search and filter captured packets.

\- Exports packet records into a CSV report.

\- Provides a Tkinter-based graphical dashboard.

\- Displays basic network traffic analysis using Matplotlib charts.



\## Technologies Used



| Technology | Purpose |

|---|---|

| Python | Main programming language |

| Scapy | Packet capturing and analysis |

| SQLite | Storing packet information |

| Tkinter | Graphical user interface |

| Matplotlib | Generating traffic charts |

| CSV | Exporting packet reports |



\## Project Structure



```text

Network-Packet-Analyzer/

├── main.py

├── database.py

├── view\_packets.py

├── filter\_packets.py

├── export\_csv.py

├── dashboard.py

├── traffic\_analysis.py

├── requirements.txt

├── README.md

├── .gitignore

└── screenshots/

```



\## Installation and Setup



\### 1. Install Python



Download and install Python from:



https://www.python.org/downloads/



\### 2. Install Npcap



Scapy uses Npcap on Windows for packet capturing.



Download it from:



https://npcap.com/



\### 3. Clone the repository



```bash

git clone https://github.com/YOUR-USERNAME/Network-Packet-Analyzer.git

```



\### 4. Open the project folder



```bash

cd Network-Packet-Analyzer

```



\### 5. Install the required packages



```bash

pip install -r requirements.txt

```



\### 6. Run the packet analyzer



Open Command Prompt as Administrator if required for packet capture.



```bash

python main.py

```



The application captures up to 50 packets and stores their information in the SQLite database.



\## Running Other Modules



View captured packets:



```bash

python view\_packets.py

```



Filter packets:



```bash

python filter\_packets.py

```



Export packet records:



```bash

python export\_csv.py

```



Open the graphical dashboard:



```bash

python dashboard.py

```



View network traffic charts:



```bash

python traffic\_analysis.py

```



\## How It Works



The application uses Scapy to capture IP packets. The captured packet information is processed to identify the source address, destination address, protocol, port numbers and packet size.



The processed information is then stored in an SQLite database. Other modules access this database to display packet history, filter records, export reports and generate visualizations.



\## Project Limitations



\- The current implementation captures up to 50 packets per execution.

\- The application focuses on basic IP packet information.

\- The dashboard displays stored packet records rather than capturing packets directly.

\- Packet capture permissions and Npcap installation are required on Windows.



\## Future Enhancements



\- Real-time graphical packet monitoring.

\- Advanced packet filtering options.

\- Improved dashboard with live statistics.

\- Network traffic anomaly detection.

\- More detailed protocol analysis.



\## Author



Developed as an MCA final-year academic project.



\## Disclaimer



This project is intended for educational purposes. Packet capturing should only be performed on networks and devices for which you have permission.


## Project Screenshots

### Dashboard
![Dashboard](screenshots/dashboard.png)

### Protocol Distribution
![Protocol Distribution](screenshots/protocol_distribution.png)

### Traffic Analysis
![Traffic Analysis](screenshots/traffic_analysis.png)



