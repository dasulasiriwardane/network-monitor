# Real-Time Network & System Telemetry Dashboard

A lightweight, full-stack network monitoring application built with Python, Flask, and JavaScript. This tool extracts hardware metrics and low-level network ICMP statistics to stream real-time data to an interactive, modern dark-theme user interface.

## 🚀 Features
- **Live Hardware Monitoring:** High-frequency tracking of CPU and RAM load percentages via `psutil`.
- **Network Telemetry Integration:** Asynchronous subprocess ICMP mapping to evaluate live latency and calculate packet loss percentages over variable window samples.
- **Asynchronous Data Stream:** Native JavaScript Fetch API polling against a local backend REST endpoint to swap UI data points dynamically without page reloads.
- **Time-Series Charting:** Dynamic plotting of resource utilization over time using `Chart.js`.

## 🛠️ Tech Stack
- **Backend:** Python 3, Flask
- **Telemetry Data:** Psutil, Subprocess (ICMP Parsing)
- **Frontend:** HTML5, CSS Grid (Modern Dark Mode), JavaScript (ES6 AJAX)
- **Data Visualization:** Chart.js

## ⚙️ Installation & Setup
1. Clone the repository:
   ```bash
   git clone [https://github.com/dasulasiriwardane/network-monitor.git](https://github.com/dasulasiriwardane/network-monitor.git)
   cd network-monitor
