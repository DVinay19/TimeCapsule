   # TimeCapsule — Messages to Your Future Self

<p align="center">
  <strong>Some memories deserve to be opened in the future.</strong>
  <br/>
  A personal time-capsule web application that allows users to write meaningful messages, preserve memories, and schedule when they become available to read.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Flask-Web%20Framework-black?style=for-the-badge&logo=flask&logoColor=white" />
  <img src="https://img.shields.io/badge/SQLite-Database-003B57?style=for-the-badge&logo=sqlite&logoColor=white" />
  <img src="https://img.shields.io/badge/Status-Active%20Development-success?style=for-the-badge" />
</p>

---

## About the Project

**TimeCapsule** is a Python-based web application built around a simple idea: write something today and rediscover it in the future.

Users can create personal capsules containing messages, thoughts, goals, or meaningful memories. Each capsule has a scheduled unlock date, keeping its contents unavailable until the selected date.

The application provides a simple workspace to manage memories, monitor locked capsules, and revisit messages when their time arrives.

Whether it's a message to your future self, a personal milestone, or a memory worth preserving, TimeCapsule gives every message its own moment in time.

##  Features

| Feature | Description |
|---|---|
|  Create Capsules | Write personal messages with custom titles |
|  Scheduled Unlocking | Choose when a capsule becomes available |
|  Locked Messages | Keep future messages hidden until their unlock date |
|  Unlocked Messages | Read capsules once their scheduled date arrives |
|  Countdown Tracking | See how many days remain before unlocking |
|  SQLite Storage | Persist capsule information locally |
|  Responsive Design | Access the application through a responsive web interface |

##  Technology Stack

| Layer | Technology |
|---|---|
| Programming Language | Python |
| Backend Framework | Flask |
| Database | SQLite |
| Frontend | HTML5 |
| Styling | CSS3 |
| Database Access | Python SQLite3 |

##  How It Works

```text
       Open TimeCapsule
              |
              ▼
       Create a Capsule
              |
              ▼
       Add Title & Message
              |
              ▼
       Select Unlock Date
              |
              ▼
       Save to SQLite
              |
              ▼
       Check Current Date
              |
        ┌─────┴─────┐
        ▼           ▼
    Still Locked   Date Reached
        |           |
        ▼           ▼
    Countdown    Unlock Message
    Displayed    Available
```

##  Getting Started

Follow these steps to run TimeCapsule locally.

### Prerequisites

- Python 3.x
- pip
- Git

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Navigate into the project directory:

```bash
cd TimeCapsule
```

### 2. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 3. Run the Application

```bash
python app.py
```

### 4. Open in Your Browser

Visit:

**http://127.0.0.1:5000**

The application will be available locally.

##  Project Structure

```text
TimeCapsule/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
│
└── capsules.db
```

*Note: The SQLite database is generated locally when the application runs and is excluded from Git commits.*

##  Privacy & Data Storage

TimeCapsule uses SQLite to store capsule information locally.

- Capsule data is persisted in a local database.
- The database file is excluded from Git commits.
- No external database service is required.
- The current demo does not include user authentication or encrypted storage.
- Scheduled unlocking is application-level functionality, not tamper-proof security.

Avoid storing sensitive personal information in the current demo.

##  Future Enhancements

The project can be extended with several features:

- **User Authentication:** Individual accounts and private capsule collections.
- **Email Notifications:** Receive reminders when capsules become available.
- **Capsule Management:** Edit and delete existing capsules.
- **Memory Attachments:** Attach photographs and documents to memories.
- **Recurring Reminders:** Schedule meaningful reminders for future dates.
- **Secure Storage:** Add encryption and stronger access controls.
- **Cloud Deployment:** Access capsules securely across devices.

##  Project Objectives

- Explore Python web application development using Flask.
- Implement persistent data storage using SQLite.
- Work with date-based scheduling and application logic.
- Build an interactive and responsive browser interface.
- Create a practical application around personal memory preservation.

##  License

This project is licensed under the MIT License. See the `LICENSE` file for details.

---

<p align="center">
  <strong>⏳ TimeCapsule</strong>
  <br/>
  <em>Write today. Remember tomorrow.</em>
  <br/><br/>
  Built with Python and Flask.
</p>
