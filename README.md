# 💰 Smart Expense Tracker

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-Web%20App-red)
![MongoDB](https://img.shields.io/badge/MongoDB-Atlas-green)
![License](https://img.shields.io/badge/License-MIT-yellow)

A modern personal finance management application built with **Streamlit**, **MongoDB Atlas**, and **Python**. The application helps users track income and expenses, manage budgets, analyze spending habits, and generate financial reports through an interactive dashboard.

---

## 🚀 Project Overview

Managing personal finances manually can be difficult and time-consuming. This Smart Expense Tracker provides a centralized platform to:

- Track income and expenses
- Categorize transactions automatically
- Set monthly budgets
- Monitor spending patterns
- Generate visual financial reports
- Store data securely in MongoDB Atlas

This project demonstrates real-world full-stack development concepts including database integration, authentication, analytics, CRUD operations, and financial reporting.

---

## 🎯 Features

### 👤 User Authentication
- User Registration
- User Login
- JWT Authentication
- Secure Session Management

### 💳 Transaction Management
- Add Income
- Add Expenses
- Auto Categorization
- Delete Transactions
- Transaction History
- Transaction Filtering

### 📊 Dashboard Analytics
- Total Income
- Total Expenses
- Current Balance
- Budget Utilization
- Expense Distribution Charts

### 💰 Budget Management
- Monthly Budget Setting
- Budget Tracking
- Budget Utilization Progress
- Overspending Alerts

### 📈 Reports & Analytics
- Income vs Expense Reports
- Category-wise Expense Analysis
- Interactive Visualizations
- Financial Summary

### ☁️ Database
- MongoDB Atlas Integration
- Persistent Data Storage
- Real-time Updates

---

# 🏗️ System Architecture

```text
User
 │
 ▼
Streamlit Frontend
 │
 ▼
Business Logic Layer
 │
 ├── Authentication
 ├── Transactions
 ├── Budgets
 └── Reports
 │
 ▼
MongoDB Atlas
```

---

# 📂 Project Structure

```text
Smart-Expense-Tracker/
│
├── app.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
│
├── config/
│   ├── auth.py
│   ├── db.py
│   └── settings.py
│
├── models/
│   ├── user_model.py
│   ├── transaction_model.py
│   └── budget_model.py
│
├── pages/
│   ├── auth_page.py
│   ├── dashboard.py
│   ├── transactions.py
│   ├── budgets.py
│   ├── reports.py
│   └── import_csv.py
│
├── utils/
│   └── categorizer.py
│
└── docs/
    ├── login.png
    ├── dashboard.png
    ├── transactions.png
    ├── reports.png
    ├── budget.png
    └── mongodb.png
```

---

# 🛠️ Tech Stack

| Technology | Purpose |
|------------|----------|
| Python | Backend Logic |
| Streamlit | Frontend UI |
| MongoDB Atlas | Cloud Database |
| PyMongo | Database Connectivity |
| JWT | Authentication |
| Pandas | Data Processing |
| Plotly | Data Visualization |
| bcrypt | Password Hashing |

---

# ⚙️ Installation

## Clone Repository

```bash
git clone https://github.com/yourusername/smart-expense-tracker.git

cd smart-expense-tracker
```

---

## Create Virtual Environment

### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

### Mac/Linux

```bash
python3 -m venv venv

source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Configure Environment Variables

Create:

```text
.env
```

Add:

```env
MONGO_URI=your_mongodb_connection_string
JWT_SECRET=your_secret_key
```

---

## Run Application

```bash
streamlit run app.py
```

Application URL:

```text
http://localhost:8501
```

---

# 📸 Application Screenshots

## 🔐 Register Page

<img width="1836" height="875" alt="P3 O s1" src="https://github.com/user-attachments/assets/6a62003c-ebf5-4a40-84d7-6be80fb8878c" />

---

## 🔐 Login Page

<img width="1850" height="716" alt="P3 O s2" src="https://github.com/user-attachments/assets/88857dea-95bb-4de3-bf10-5da52e016f6c" />

---

## 📊 Dashboard

<img width="1909" height="643" alt="P3 O s3" src="https://github.com/user-attachments/assets/2b9b299f-da8a-49b9-9c7e-03d8a790e509" />


---

## Navigation Bar

<img width="430" height="635" alt="P3 O s4" src="https://github.com/user-attachments/assets/8027d410-ec6a-433d-bcc9-256663dfaef5" />

---

## 💳 Transactions

<img width="1915" height="652" alt="P3 O s5" src="https://github.com/user-attachments/assets/a82f865d-1ebd-4396-a8d9-b952b2f71554" />

<img width="1543" height="734" alt="P3 O s6" src="https://github.com/user-attachments/assets/ed05904e-9661-4d88-94cb-d3d6022d8a80" />

<img width="1856" height="690" alt="P3 O s7" src="https://github.com/user-attachments/assets/348acace-b776-49ac-8212-e3bf12782de7" />

---

## 💰 Budget Manager

<img width="1899" height="664" alt="P3 O s8" src="https://github.com/user-attachments/assets/348266b0-9ef0-47a0-8272-956f5672c960" />

---

## 📈 Reports

<img width="1409" height="650" alt="P3 O s10" src="https://github.com/user-attachments/assets/7d35c9d0-dbed-4d95-89db-d8de5b6aa7fe" />

<img width="1459" height="676" alt="P3 O s11" src="https://github.com/user-attachments/assets/db38f3ad-0ea9-488c-bb6e-40efb51bb12b" />

---

## ☁️ MongoDB Atlas

<img width="1450" height="677" alt="P3 O s12" src="https://github.com/user-attachments/assets/2161971c-41b8-4033-a7f6-1036f8fba0f9" />

---

# 📊 Database Collections

### Users

```json
{
  "_id": "...",
  "email": "user@gmail.com",
  "password": "hashed_password"
}
```

### Transactions

```json
{
  "_id": "...",
  "email": "user@gmail.com",
  "amount": 500,
  "type": "Expense",
  "description": "Zomato Order",
  "category": "Food"
}
```

### Budgets

```json
{
  "_id": "...",
  "email": "user@gmail.com",
  "budget": 50000
}
```

---

# 🔮 Future Enhancements

- CSV Import
- Excel Import
- PDF Reports
- Email Notifications
- AI Expense Categorization
- Expense Forecasting
- Recurring Transactions
- Multi-Currency Support
- Mobile Responsive UI
- Streamlit Cloud Deployment

---

# 🎓 Learning Outcomes

Through this project I learned:

- Streamlit Application Development
- MongoDB Atlas Integration
- CRUD Operations
- Authentication & Authorization
- Financial Data Analytics
- Dashboard Development
- Data Visualization
- Software Architecture Design
- Git & GitHub Workflow

---

# 👨‍💻 Author

**Shweta**

Full Stack Developer | Python Developer | Data Analytics Enthusiast

---

# ⭐ Support

If you found this project useful:

⭐ Star the repository

🍴 Fork the repository

🛠️ Contribute improvements

📢 Share with others
