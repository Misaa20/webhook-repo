# GitHub Webhook Receiver

A Flask application that receives GitHub webhook events (Push, Pull Request, Merge), stores them in MongoDB, and displays them in a real-time polling UI.

## Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure Environment

Create a `.env` file from the example:

```bash
cp .env.example .env
```

Edit `.env` with your MongoDB connection details:

```
MONGO_URI=mongodb://localhost:27017/
DB_NAME=github_webhooks
```

### 3. Start MongoDB

Make sure MongoDB is running on your machine or use a cloud MongoDB service.

### 4. Run the Application

```bash
python app.py
```

The application will start on `http://localhost:5000`

## Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Main UI - displays events with 15-second polling |
| `/webhook` | POST | Receives GitHub webhook payloads |
| `/api/events` | GET | Returns all events as JSON |

## GitHub Webhook Setup

1. Go to your `action-repo` repository on GitHub
2. Navigate to **Settings** → **Webhooks** → **Add webhook**
3. Configure:
   - **Payload URL**: `https://your-deployed-url/webhook`
   - **Content type**: `application/json`
   - **Events**: Select "Pushes" and "Pull requests"
4. Click **Add webhook**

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

## Event Display Format

- **PUSH**: `{author} pushed to {to_branch} on {timestamp}`
- **PULL_REQUEST**: `{author} submitted a pull request from {from_branch} to {to_branch} on {timestamp}`
- **MERGE**: `{author} merged branch {from_branch} to {to_branch} on {timestamp}`

## For Local Testing with ngrok

To test webhooks locally, use ngrok to expose your local server:

```bash
ngrok http 5000
```

Use the generated HTTPS URL as your webhook payload URL in GitHub.
