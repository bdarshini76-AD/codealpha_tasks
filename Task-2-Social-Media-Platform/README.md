# SocialConnect – Social Media Platform

## About the Project

SocialConnect is a Django-based social media web application that allows users to connect, share posts, interact with others, and communicate through private messages.

## Features

- User Registration and Login
- User Profile Management
- Profile Picture Upload
- Create Posts with Images
- Like and Comment on Posts
- Follow and Unfollow Users
- Followers and Following Lists
- Notifications System
- Unread Notification Counter
- Private Messaging
- WhatsApp-Style Chat Interface
- Message Read Receipts
- Unread Message Counter
- Responsive Mobile Design

## Technologies Used

- Python
- Django
- HTML5
- CSS3
- JavaScript
- SQLite
- Pillow
- Visual Studio Code

## Project Structure

```text
Task-2-Social-Media-Platform/
├── accounts/
├── messaging/
├── posts/
├── socialmedia_config/
├── templates/
├── static/
├── media/
├── screenshots/
├── manage.py
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/bdarshini76-AD/codealpha_tasks.git
```

### 2. Open Task 2 Folder

```bash
cd codealpha_tasks/Task-2-Social-Media-Platform
```

### 3. Create Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Apply Database Migrations

```bash
python manage.py migrate
```

### 7. Run the Development Server

```bash
python manage.py runserver
```

### 8. Open in Browser

http://127.0.0.1:8000/

## Screenshots

### Home Page
![Home Page](screenshots/home%20page.png)

### Registration Page
![Registration Page](screenshots/REG.png)

### Login Page
![Login Page](screenshots/LOG%20IN.png