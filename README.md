# 🌟 Career Recommender System (AI-Driven Personality Based Career Predictor)

A smart career recommendation web app built using **Python, Flask, and SQLite**, designed to analyze user personality traits and predict the most suitable career path using an intelligent scoring model.

This project includes:
- ✨ Personality Trait Extraction
- 🎯 AI-style Career Matching Engine
- 📊 Admin Dashboard & Analytics
- 👤 Login System
- 🎨 Modern UI with animations
- 🗄 Full Database Integration

---

## 🚀 **Live Tech Stack**
**Frontend:** HTML, CSS (Glassmorphism UI), Jinja  
**Backend:** Python, Flask  
**Database:** SQLite  
**Version Control:** Git & GitHub  
**Environment:** Virtual Environment (venv)

---

## 🎯 **Project Overview**

This Career Recommender System takes a 12-question personality quiz and intelligently maps each answer to hidden personality traits like:

- logical  
- creative  
- analytical  
- leadership  
- risk-aware  
- tech-minded  
- visual-thinking  
- social  
- organized  

Using these traits, the app matches users with one of **five career options**:

1. 🧑‍💻 **Software Developer**  
2. 🎨 **UI/UX Designer**  
3. 📋 **Project Manager**  
4. 📊 **Data Scientist**  
5. 🔐 **Cybersecurity Analyst**

The backend uses a scoring algorithm to
- count detected traits
- match user traits to required traits for each career
- recommend the best match based on highest score

---

## 🧠 **How the AI Trait Engine Works**
Each quiz answer corresponds to multiple personality traits.

Example:
- “coding” → logical, tech-minded, problem-solving  
- “visual thinking” → creative, imaginative  
- “leading a team” → leadership, social  

These traits are counted, and based on the traits score, the system predicts the right career.

---

## 📊 **Admin Dashboard**
Login as **admin** to view:

- Total quiz submissions  
- Count of students choosing each career  
- Latest 10 submissions  
- Username & recommended career  
- Timestamp  

This dashboard helps teachers get class-level insights.

---

## 🤝 **Features**
### For Students:
- Simple login  
- Modern animated UI  
- Personality-based questions  
- Career recommendation  
- Top 3 personality traits shown  

### For Admin:
- Admin-only dashboard  
- Career distribution statistics  
- Recent submissions  
- Secure session-based access  

---

## 📂 **Project Structure**
```
career_recommender/
│── app.py
│── create_table.py
│── database.py
│── career.db
│── requirements.txt
│
├── templates/
│   ├── index.html
│   ├── login.html
│   ├── quiz.html
│   ├── result.html
│   └── dashboard.html
│
├── static/
│   ├── css/style.css
│   └── images/
│       └── spacebg.jpeg
│
└── venv/
```

---

## 🛠 **Setup & Installation (Run Locally)**

### 1️⃣ Clone the Repository
```
git clone https://github.com/apparnasingh0904-hue/career-recommender.git
cd career-recommender
```

### 2️⃣ Install Dependencies
```
pip install -r requirements.txt
```

### 3️⃣ Create Database
```
python create_table.py
```

### 4️⃣ Run the Server
```
python app.py
```

### 5️⃣ Open in Browser  
```
http://127.0.0.1:5000/
```

---

## 👩‍🏫 **How to Use**
- User logs in (any name)
- Takes the 12-question quiz
- AI engine identifies personality traits
- System recommends the best-matched career
- Admin logs in with username: **admin**
- Admin can view dashboard analytics

---

## 📈 **Future Enhancements**
- Add more careers (AI Engineer, Cloud Architect, Product Designer)
- Add detailed career roadmap for each recommendation
- Add authentication with password
- Add student profile page
- Add export to PDF (Report Card)
- Deploy on Render / Railway for live hosting

---

## ✨ **Author**
**Oshin Singh**  
B.Tech CS(DS) — 5th Semester  
Ambitious, creative, and passionate about building tech that helps people.

---
---

## 🌟 **Contributions**
Pull requests are welcome.  
For major changes, open an issue first to discuss your ideas.

