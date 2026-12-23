
# CivicAI – Smart Civic Issue Reporting System

CivicAI is an AI-powered civic issue reporting and management platform that helps citizens report public infrastructure problems and enables administrators to manage and resolve complaints efficiently.

The system automatically analyses reported issues, predicts their priority, and assigns them to the appropriate government department.

## 🚀 Features

### 👤 Citizen Features
- Submit civic complaints with name and contact details.
- Report issues with descriptions and image uploads.
- Add complaint locations.
- Automatically receive a unique complaint tracking ID.
- Track complaint status and updates.
- View reported civic issues on an interactive map.

### 🤖 AI-Powered Classification
- Automatically identifies civic issue categories.
- Predicts complaint priority (High, Medium, Low).
- Assigns complaints to the relevant department.
- Provides confidence information for classification.

### 🛠️ Admin Features
- Secure administrator login.
- View and manage submitted complaints.
- Filter complaints by category, priority, status and department.
- Update complaint status.
- Reassign complaints to departments.
- Monitor complaint statistics and progress.

## 🏢 Supported Departments

- Roads & Infrastructure
- Solid Waste Management
- Water Supply & Sewerage
- Electricity / Street Lighting
- General Administration

## 💻 Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| SQLite | Database |
| HTML5 | Frontend structure |
| CSS3 | Styling |
| JavaScript | Frontend interactions |
| AI Classification Engine | Issue classification and priority prediction |

## 📂 Project Structure

```text
CivicAI/
│
├── app.py
├── ai_engine.py
├── streamlit_app.py
├── requirements.txt
│
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── report.html
│   ├── track.html
│   ├── map.html
│   ├── login.html
│   └── admin.html
│
├── static/
│   ├── css/
│   ├── js/
│   └── uploads/
│
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/sanjanagowda006-hub/civic-1-.git
```

### 2. Navigate to the project folder

```bash
cd civic-1-
```

### 3. Create a virtual environment

```bash
python3 -m venv venv
```

### 4. Activate the environment

For macOS/Linux:

```bash
source venv/bin/activate
```

For Windows:

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python3 app.py
```

### 7. Open in your browser

```text
http://127.0.0.1:5000
```

## 🔐 Admin Configuration

The application supports environment variables for administrator credentials and security configuration.

Set the following environment variables before deployment:

- `ADMIN_USER` – Administrator username
- `ADMIN_PASS` – Administrator password
- `SECRET_KEY` – Flask session security key
- `CIVICAI_DB` – Optional database path

Always use strong credentials and keep secret values private.

## 🎯 Project Objective

The main objective of CivicAI is to improve communication between citizens and civic authorities by simplifying complaint registration, automating issue classification, prioritising urgent problems and improving complaint tracking.

## 🔮 Future Enhancements

- Advanced machine learning-based classification.
- Real-time notifications.
- Improved complaint analytics.
- Integration with government civic platforms.
- Automated complaint resolution monitoring.

## 👩‍💻 Author

**Sanjana Gowda**

GitHub: https://github.com/sanjanagowda006-hub

---

⭐ If you find this project useful, consider giving the repository a star!
