# Sentiment Analysis Web App

A machine learning web application to perform **sentiment analysis** on user input text. The app classifies text as **positive** or **negative** using a trained deep learning model.

---

## 🚀 Features

- Analyze text sentiment instantly through a web interface.
- Pre-trained model for fast predictions.
- Simple and clean GUI.
- Lightweight and easy to deploy.

---

## 📂 Project Structure
sentiment-analysis-comparison/
│
├─ app/ # Flask web app
│ ├─ app.py # Main application file
│ └─ templates/
│ └─ index.html # HTML template for GUI
│
├─ notebook/ # Jupyter notebooks for training and experimentation
│
├─ models/ # Saved trained models (e.g., CNN)
│
├─ requirements.txt # Python dependencies
│
├─ .gitignore # Files and folders to ignore (e.g., venv, data)



---

## 🛠 Installation

1. Clone the repository:

```bash
git clone https://github.com/arrach-imane/sentiment-analysis-comparison.git
cd sentiment-analysis-comparison


Create and activate a Python virtual environment:

python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate


Install dependencies:

pip install -r requirements.txt


Launch the Flask app:

python app/app.py


Open your browser and go to:

http://127.0.0.1:5000

🧠 Usage

Enter a text review in the input box.

Click Analyze.

The sentiment prediction (Positive or Negative) appears below.

⚡ Technologies

Python 3.10+

TensorFlow / Keras

Flask

Numpy, Pandas, Scikit-learn

HTML, CSS for GUI

🔒 Notes

Large datasets and trained models are not included in the GitHub repo to avoid exceeding size limits. Download datasets separately if needed.

Ensure requirements.txt contains all necessary Python packages.
