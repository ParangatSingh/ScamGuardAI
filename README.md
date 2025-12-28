# ScamGuardAI 🚨

ScamGuardAI is an AI-powered system designed to detect scam emails and messages, identify user intent, provide clear reasoning behind predictions, and display recent scam-related news in real time.

---

## 🔍 Problem Statement

Online scams are becoming increasingly sophisticated, making it difficult for users to distinguish between legitimate and fraudulent messages. ScamGuardAI helps users by:
- Classifying messages as **Scam**, **Not Scam**, or **Uncertain**
- Identifying the **intent** of the message
- Providing **explainable reasoning** for transparency
- Displaying **recent scam news** to increase awareness

---

## ⚙️ Key Features

- 📨 Scam Classification (Scam / Not Scam / Uncertain)
- 🎯 Intent Detection (e.g., phishing, financial fraud, impersonation)
- 🧠 AI-generated reasoning for explainability
- 📰 Real-time scam news using internet search
- 🎛 Adjustable slider to control number of recent scam news articles
- 🌐 Interactive Streamlit web interface

---

## 🛠 Tech Stack

- **Python**
- **Streamlit** – Web UI
- **Google Gemini API** – LLM-based reasoning
- **Pandas / NumPy** – Data handling
- **Scikit-learn** – Evaluation utilities

---

## 📂 Project Structure

scamguard-ai/
├── app.py
├── scam_classifier.py
├── prompt.py
├── schema.py
├── internet_search.py
├── dataset.csv
├── evaluation.py
├── run_evaluation.py
├── requirements.txt
├── README.md


---

## 🚀 Setup Instructions

1. Clone the repository:
```bash
git clone https://github.com/your-username/scamguard-ai.git
cd scamguard-ai

2. Create and activate virtual environment:
python -m venv venv
source venv/bin/activate   # Windows:venv\Scripts\activate

3. Install dependencies:
pip install -r requirements.txt

4. Create a .env file and add your API key:
GEMINI_API_KEY=your_api_key_here

5. Run the Streamlit app:
streamlit run app.py
