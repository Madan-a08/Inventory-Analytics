# 📦 Smart Inventory & Demand Analytics Dashboard

## 📊 Overview
This project is a web-based dashboard designed to analyze and visualize **inventory management data**.  
It helps businesses monitor stock levels, supplier performance, and demand patterns to optimize inventory decisions.

---

## 🚀 Features
- 📊 Inventory KPIs (Total Products, Low Stock Items, Inventory Value, Avg Demand)
- ⚠️ Low Stock Alerts System
- 📦 Supplier-wise Stock Analysis
- 📉 Demand vs Stock Visualization
- 📄 Inventory Health Report (PDF Generation)
- 🔄 Real-time data fetching via REST APIs

---

## 🛠️ Tech Stack
- **Backend:** Flask (Python)
- **Data Processing:** Pandas
- **Frontend:** HTML, CSS, JavaScript
- **Visualization:** Chart.js
- **Report Generation:** FPDF
- **API Handling:** Flask REST APIs + CORS

---

## 📸 Screenshots

### 📌 Dashboard View
![Dashboard](screenshots/dashboard.jpeg)

### 📌 Supplier Analysis Chart
![Chart](screenshots/chart.jpeg)

### 📌 Inventory Report
![Report](screenshots/report.jpeg)

---

## 📁 Project Structure
ecommerce-dashboard/
│
├── backend/
│ ├── inventory_app.py
│ └── inventory_generator.py
│
├── frontend/
│ ├── index.html
│ ├── style.css
│ └── script.js
│
├── data/
│ └── inventory_data.csv
│
├── reports/
│ └── inventory_report.pdf
│
├── screenshots/
│ ├── dashboard.jpeg
│ ├── chart.jpeg
│ └── report.jpeg
│
├── README.md
└── .gitignore

---

## ⚙️ How to Run Locally

### 1️⃣ Clone the repository
```bash
git clone https://github.com/your-username/inventory-dashboard.git
cd inventory-dashboard