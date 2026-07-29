# 🎓 Telangana College Recommendation System Using Machine Learning

## 📌 Project Overview

The Telangana College Recommendation System is a web-based application developed using **Python** and **Streamlit**. It helps TG EAPCET students find suitable engineering colleges based on their **rank**, **category**, **gender**, **preferred branch**, and **district**.

The project also includes a **Machine Learning model (Random Forest Regressor)** trained on historical TG EAPCET counselling data to demonstrate the application of Machine Learning techniques.

---

## 🎯 Objectives

- Recommend engineering colleges based on TG EAPCET rank.
- Reduce the time required to search through counselling PDFs.
- Provide an easy-to-use web interface.
- Demonstrate the use of Machine Learning in educational guidance.

---

## 🚀 Features

- 🎓 College recommendations based on TG EAPCET rank
- 📍 District-wise filtering
- 📚 Branch-wise filtering
- 👨 Gender-based filtering
- 🏷️ Category-wise filtering
- 📊 Admission chance indicator
- 📥 Download recommendations as CSV
- 💻 Interactive Streamlit web application

---

## 🛠️ Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- Scikit-learn
- Joblib

---

## 🤖 Machine Learning

### Algorithm Used

**Random Forest Regressor**

### Why Random Forest?

- High prediction accuracy
- Reduces overfitting
- Handles large datasets efficiently
- Produces stable predictions

---

## 📂 Dataset

Dataset Used:

**TG EAPCET 2025 First Phase Last Rank Dataset**

The dataset contains:

- Institute Name
- Institute Code
- District
- Branch
- Category-wise Closing Ranks
- College Type
- Co-Education

---

## ⚙️ Data Preprocessing

The following preprocessing steps were performed:

- Data cleaning
- Column renaming
- District code mapping
- Label Encoding
- Feature selection
- Train-Test Split

---

## 📈 Project Workflow

```text
User Input
      │
      ├────────────► Machine Learning Model
      │                  │
      │                  ▼
      │         Predicted Closing Rank
      │
      └────────────► Official Dataset
                         │
                         ▼
              Recommended Colleges
                         │
                         ▼
                 Display in Streamlit
                         │
                         ▼
                 Download CSV Report
```

---

## 📁 Project Structure

```
Telangana_College_Recommendation_System/
│
├── app.py
├── College_Recommendation_System_Final.ipynb
├── college_model.pkl
├── label_encoders.pkl
├── TGEAPCET_2025_LASTRANKS_FirstPhase.csv
├── requirements.txt
└── README.md
```

---

## ▶️ Installation

Clone the repository

```bash
git clone https://github.com/your-username/Telangana_College_Recommendation_System.git
```

Go to the project folder

```bash
cd Telangana_College_Recommendation_System
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
streamlit run app.py
```

---

## 📊 Output

The application displays:

- Institute Name
- District
- Branch
- Closing Rank
- Difference
- Admission Chance

Students can also download the recommendations as a CSV file.

---

## 🔮 Future Enhancements

- AI Chatbot Integration
- Future Cutoff Prediction
- Student Login System
- Multi-Round Counselling Support
- Mobile Application

---

## 👨‍💻 Developer

**Shaik Mujahid**

B.Tech – Computer Science Engineering (AI & ML)

Lords Institute of Engineering & Technology

---

## 📄 License

This project is developed for educational purposes.
