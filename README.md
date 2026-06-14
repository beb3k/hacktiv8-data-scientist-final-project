# Lab Results Interpretation Assistant

A small Streamlit app that helps users understand medical lab results in plain language.

The app uses Google Gemini to explain common lab values, summarize patterns across multiple results, and present the information in a calm, readable way. It can run locally or be shared temporarily through `ngrok`.

Created as a proof of concept for the Hacktiv8 LLM Based Tools and Gemini API Integration for Data Scientists program's final project

## What This Project Does

- Accepts lab-result text or questions through a chat interface
- Streams Gemini responses directly into the app
- Keeps chat history during the active Streamlit session
- Can expose the local app through a public `ngrok` URL
- Supports a single startup command for convenience

## Tech Stack

- Python 3.13
- Streamlit
- Google Gen AI SDK
- pyngrok
- python-dotenv

## Project Structure

```text
hacktiv8-data-scientist-final-project/
|-- .env.example
|-- .gitignore
|-- .streamlit/
|   `-- config.toml
|-- app.py
|-- start.py
|-- tunnel.py
|-- requirements.txt
`-- README.md
```

## Requirements

Before starting, make sure you have:

- Python 3.13 installed
- A Google Gemini API key
- An `ngrok` auth token

## Installation

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd hacktiv8-data-scientist-final-project
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

Git Bash:

```bash
source venv/Scripts/activate
```

PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Command Prompt:

```cmd
venv\Scripts\activate.bat
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Create your `.env` file

Copy `.env.example` to `.env`, then add your real credentials:

```env
GOOGLE_API_KEY=your-google-api-key
NGROK_AUTH_TOKEN=your-ngrok-auth-token
```

## How To Run

### Recommended: start everything with one command

```bash
python start.py
```

This starts:

- the Streamlit app on `http://localhost:8501`
- the `ngrok` public tunnel

Press `Ctrl+C` to stop both.

### Run the app and tunnel separately

Terminal 1:

```bash
streamlit run app.py
```

Terminal 2:

```bash
python tunnel.py
```

## Environment Variables

The project expects these values in `.env`:

| Variable | Required | Purpose |
|----------|----------|---------|
| `GOOGLE_API_KEY` | Yes | Used to call Gemini |
| `NGROK_AUTH_TOKEN` | Yes | Used to create the public tunnel |

If either value is missing, the app now stops early with a clear message instead of failing silently.

## How The App Works

1. The user enters lab results or a question.
2. The app sends the message to a Gemini chat session.
3. The response is streamed into the UI as readable text.
4. The conversation is stored in Streamlit session state for the current session.

## Troubleshooting

### Missing API key or ngrok token

If startup stops immediately, check that your `.env` file exists and contains:

- `GOOGLE_API_KEY`
- `NGROK_AUTH_TOKEN`

### `httpx.ConnectError` or connection refused

If Gemini requests fail with connection errors, check whether your terminal session has bad proxy settings:

```bash
env | grep -i proxy
```

If you see values like `127.0.0.1:9`, your terminal session is trying to send internet traffic to a dead local proxy.

### ngrok starts but cannot connect

This is usually also a network or proxy issue. Check:

- your `NGROK_AUTH_TOKEN`
- local proxy environment variables
- firewall or network restrictions

## Notes

- This app is for general educational interpretation only.
- It is not a medical diagnosis tool.
- The checked-in Streamlit config uses safer defaults for browser protection.

## License

This project is licensed under the MIT License.