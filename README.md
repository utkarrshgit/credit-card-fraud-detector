# Credit Card Fraud Detector

A full-stack application designed to detect fraudulent credit card transactions using machine learning. This project features a Python-based backend and a dedicated frontend for user interaction.

---

## 🚀 Features

- **Real-time Detection:** Identify potential fraudulent transactions instantly.
- **ML Integration:** Powered by Python-based machine learning models.
- **Modern UI:** Simple and intuitive interface for entering transaction details.

---

## 📂 Project Structure

```text
credit-card-fraud-detector/
├── backend/     # Python API and Machine Learning logic
├── frontend/    # User interface files
└── venv/        # Virtual environment (local only)
```

---

## 🛠️ Tech Stack

- **Backend:** Python (Flask/FastAPI), Scikit-Learn/Pandas (for ML)
- **Frontend:** HTML, CSS, JavaScript (or specify if using React/Vue)
- **Environment:** Managed via Python Virtual Environments

---

## ⚙️ Installation & Setup

### 1. Clone the repository
```bash
git clone [https://github.com/utkarrshgit/credit-card-fraud-detector.git](https://github.com/utkarrshgit/credit-card-fraud-detector.git)
cd credit-card-fraud-detector
```

### 2. Backend Setup
- Navigate to the backend folder:
  ```bash
  cd backend
  ```
- Create and activate a virtual environment:
  ```bash
  python3 -m venv venv
  source venv/bin/activate  # On Mac/Linux
  ```
- Install dependencies:
  ```bash
  pip install -r requirements.txt
  ```
- Run the backend server:
  ```bash
  python app.py
  ```
### 3. Frontend Setup
- Open a new terminal tab and navigate to the frontend folder:
  ```bash
  cd frontend
  ```
- Open `index.html` in your browser or run your development server.

---

## 📝 How it Works

- The user inputs transaction details (e.g., amount, location, time) into the frontend.
- The data is sent to the Python backend API.
- The Machine Learning model processes the data and returns a "Fraud" or "Legitimate" classification.
- The result is displayed back to the user on the UI.
