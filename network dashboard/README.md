**Network Traffic Monitoring Dashboard:**



A lightweight web-based application built with \*\*Python\*\* and \*\*Flask\*\* for monitoring network traffic in real time. The dashboard displays upload/download speed, detects devices on the local network, stores traffic data in SQLite, and generates alerts when high network traffic is detected.



\---



**Features:**



* Real-time network traffic monitoring
* Live upload and download speed
* Local network device scanning using Scapy
* Traffic history stored in SQLite
* High traffic detection and alerts
* Interactive dashboard with live updates
* Displays system hostname and IP address



\---



**Tech Stack:**



| Technology | Purpose |

|------------|---------|

| Python | Backend |

| Flask | Web Framework |

| Scapy | Network Device Scanning |

| psutil | Network Statistics |

| SQLite | Database |

| HTML/CSS | Frontend |

| JavaScript | Live Data Updates |



\---



**Project Structure:**



```

network-dashboard/

│── app.py                 # Main Flask application

│── network.db             # SQLite database

│── view\_db.py             # View stored traffic records

│── templates/

│   └── index.html         # Dashboard UI

│── screenshot/            # Project screenshots

└── README.md

```



\---



**How It Works:**



1\. The Flask server starts the application.

2\. `psutil` continuously monitors upload and download speeds.

3\. `Scapy` scans the local network to detect connected devices.

4\. Traffic information is stored in an SQLite database.

5\. The dashboard fetches updated data every few seconds.

6\. If download traffic exceeds the predefined threshold, an alert is displayed.



\---



**API Endpoints:**



| Endpoint | Description |

|----------|-------------|

| `/` | Opens the dashboard |

| `/data` | Returns network statistics as JSON |

| `/devices` | Returns detected devices on the network |



\---



Database Schema:



\*\*traffic\*\*



| Column | Type |

|--------|------|

| id | INTEGER |

| ip | TEXT |

| upload | REAL |

| download | REAL |

| alert | TEXT |

| timestamp | DATETIME |



\---



**Steps involved**:



cd "C:\\Users\\HP\\OneDrive\\Desktop\\network dashboard"

```



Run the project



```bash

python app.py

```



Open your browser and visit:



```

http://127.0.0.1:5000

```



\---



**Screenshots**

├── dashboard.png          

├── alert.png              

├── server-logs.png        

└── server-running.png     



\---



**Future Enhancements:**



\- Machine learning-based anomaly detection

\- Email notifications

\- PDF report generation

\- Authentication system

\- Network usage analytics

\- Protocol-wise traffic analysis



\---



**License:**



This project is developed for educational and academic purposes.

