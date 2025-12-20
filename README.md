# 🎙️ Smart Voice-Based Assistant with Data Logging

A Python-based smart voice assistant that executes user commands using speech recognition, logs interactions into an SQL database, and provides analytical insights through a web-based dashboard.

---

## 🚀 Features
- Voice command recognition and execution  
- SQL-based logging of commands and responses  
- Data analysis using Pandas  
- Interactive web dashboard with analytics and charts  
- Reminder management system  
- ML-ready feature generation  

---

## 🛠️ Tech Stack
**Backend:** Python, SQL (MySQL / SQLite)  
**Data & Analytics:** Pandas, NumPy, Matplotlib, Seaborn  
**Frontend:** HTML, CSS, JavaScript, Chart.js  

---

## 📂 Project Structure
Smart-Voice-Assistant/
│
├── app.py               # Backend server (API & routing)
├── smartVoice.py        # Voice assistant logic
├── smart.py             # Data analysis & ML-ready processing
├── smart.sql            # Database schema & stored procedures
│
├── frontend/
│   ├── index.html       # Dashboard UI
│   ├── smart.css        # Styling (aesthetic gradients)
│   └── smart.js         # Dashboard logic & charts
│
├── assistant_logs.db    # SQLite database (or MySQL setup)
├── ml_features.csv      # Generated ML-ready features
└── README.md
generation

🔮 Future Enhancements

NLP-based intent classification

Real-time dashboard updates

User authentication

Cloud deployment (Railway / Render)

Advanced ML models for command prediction
