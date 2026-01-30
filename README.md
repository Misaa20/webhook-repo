# Dev Assessment - Webhook Receiver

Flask webhook receiver for GitHub events. Captures Push, Pull Request, and Merge actions and displays them in a real-time polling UI.

---

## Setup

### Create a new virtual environment

```bash
pip install virtualenv
```

### Create the virtual env

```bash
virtualenv venv
```

### Activate the virtual env

```bash
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

### Install requirements

```bash
pip install -r requirements.txt
```

### Configure Environment

Create a `.env` file from the example:

```bash
cp .env.example .env
```

Edit `.env` with your MongoDB connection details:

```
MONGO_URI=mongodb+srv://username:password@cluster.mongodb.net/
DB_NAME=github_webhooks
```

### Run the flask application

```bash
python run.py
```

---

## Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Main UI - displays events with 15-second polling |
| `/webhook/receiver` | POST | Receives GitHub webhook payloads |
| `/api/events` | GET | Returns all events as JSON |

---

## GitHub Webhook Setup

1. Go to your `action-repo` repository on GitHub
2. Navigate to **Settings** → **Webhooks** → **Add webhook**
3. Configure:
   - **Payload URL**: `https://your-deployed-url/webhook/receiver`
   - **Content type**: `application/json`
   - **Events**: Select "Pushes" and "Pull requests"
4. Click **Add webhook**

---

## MongoDB Schema

```json
{
  "request_id": "string",
  "author": "string",
  "action": "PUSH | PULL_REQUEST | MERGE",
  "from_branch": "string",
  "to_branch": "string",
  "timestamp": "UTC datetime string"
}
```

---

## Event Display Format

- **PUSH**: `{author} pushed to {to_branch} on {timestamp}`
- **PULL_REQUEST**: `{author} submitted a pull request from {from_branch} to {to_branch} on {timestamp}`
- **MERGE**: `{author} merged branch {from_branch} to {to_branch} on {timestamp}`

---

## Project Structure

```
webhook-repo/
├── app/
│   ├── __init__.py       # Flask app factory
│   ├── extensions.py     # MongoDB connection
│   └── routes/
│       ├── __init__.py   # Route registration
│       ├── webhook.py    # Webhook endpoint
│       └── events.py     # API and UI routes
├── templates/
│   └── index.html        # UI template
├── static/
│   └── style.css         # Styling
├── run.py                # Entry point
├── requirements.txt      # Dependencies
└── .env.example          # Environment template
```
