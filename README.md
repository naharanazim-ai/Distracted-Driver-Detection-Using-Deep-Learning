# Distracted Driver Detection Using Deep Learning

This project detects distracted driver behaviours (texting, calling, eating, etc.) using a CNN.
A real-time webcam/image feed is analysed and, if distraction is detected, the system can optionally send a WhatsApp alert to the driver.

---

## 🚗 Features
- Real-time driver activity detection
- CNN-based classification model
- Streamlit web interface (supports image upload / camera input)
- Optional WhatsApp alert via PyWhatKit
- Helps reduce distraction-related accidents

---

## 🧠 Classes Detected
| Code | Activity                   |
|------|----------------------------|
| c0   | Safe Driving               |
| c1   | Texting (Right Hand)       |
| c2   | Talking on Phone (Right)   |
| c3   | Texting (Left Hand)        |
| c4   | Talking on Phone (Left)    |
| c5   | Operating Vehicle Controls |
| c6   | Drinking                   |
| c7   | Reaching Behind            |
| c8   | Hair & Makeup              |
| c9   | Talking to Passenger       |

---

## 🖥️ How to Run

### 1) Create & activate a virtual environment (Windows)

> **Recommended Python Version:** 3.10 or 3.11  
> If you are using Python 3.13, TensorFlow may not install. In that case, install Python 3.10 and use: `py -3.10` instead of `py`.

```powershell
py -3.10 -m venv .venv
.\.venv\Scripts\activate
python -m pip install --upgrade pip

pip install -r requirements.txt

streamlit run main.py

### 4) (Optional) WhatsApp Alert
Make sure **WhatsApp Web** is logged in before sending alerts.

---

## 📂 Project Structure
project-root/
│ README.md
│ requirements.txt
│ class_name_map.json
│
├─ main.py # Streamlit UI
├─ driver_prediction.py # Loads model & predicts class
├─ message.py # Sends WhatsApp alert
└─ predict_distracted.py # (Optional) Video detection pipeline


---

## 🏁 Conclusion
This system detects distracted driver behaviours in real time and can notify the driver instantly, improving awareness and reducing distraction-related accidents.

---

## 🔗 GitHub Repository Link
(Will be added after upload)
