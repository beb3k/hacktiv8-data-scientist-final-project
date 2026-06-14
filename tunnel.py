import os
from dotenv import load_dotenv
from pyngrok import ngrok

# Load environment variables
load_dotenv()

ngrok_auth_token = os.getenv("NGROK_AUTH_TOKEN")

if not ngrok_auth_token:
    raise SystemExit("Missing NGROK_AUTH_TOKEN. Add it to your .env file before starting the tunnel.")

# Set ngrok auth token
ngrok.set_auth_token(ngrok_auth_token)

# Create tunnel to Streamlit port
public_url = ngrok.connect(8501)
print(f"Public URL: {public_url}")
print("Press Ctrl+C to close the tunnel...")

# Keep the tunnel open
try:
    input()
except KeyboardInterrupt:
    print("\nClosing tunnel...")
    ngrok.kill()
