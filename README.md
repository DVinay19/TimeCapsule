 # TimeCapsule — Messages to Your Future Self

TimeCapsule is a Python web application that lets users write personal messages, preserve meaningful memories, and schedule when those messages become available to read.

## Features

- Create personal time capsules with a title and message.
- Set a scheduled unlock date.
- View locked and unlocked messages.
- Track the days remaining until a capsule unlocks.
- Store capsule data locally using SQLite.
- Responsive interface built with HTML and CSS.

## Tech Stack

- Python
- Flask
- SQLite
- HTML5
- CSS3

## Getting Started

1. Clone this repository.
2. Install dependencies:

   `python -m pip install -r requirements.txt`

3. Start the application:

   `python app.py`

4. Open `http://127.0.0.1:5000` in your browser.

## Privacy

Capsule data is stored in a local SQLite database. The database is excluded from Git commits. This demo does not provide user accounts or secure, tamper-proof message locking.

## Future Improvements

- User authentication
- Email reminders when capsules unlock
- Capsule editing and deletion
- Secure deployment and storage

## License

This project is available under the MIT License.
