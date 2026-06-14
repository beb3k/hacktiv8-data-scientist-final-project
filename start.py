import os
import signal
import subprocess
import sys
import time
from dotenv import load_dotenv
from pyngrok import ngrok

# Load environment variables
load_dotenv()

google_api_key = os.getenv("GOOGLE_API_KEY")
ngrok_auth_token = os.getenv("NGROK_AUTH_TOKEN")

if not google_api_key:
    raise SystemExit("Missing GOOGLE_API_KEY. Add it to your .env file before starting the app.")

if not ngrok_auth_token:
    raise SystemExit("Missing NGROK_AUTH_TOKEN. Add it to your .env file before starting the app.")

# Set ngrok auth token
ngrok.set_auth_token(ngrok_auth_token)

# Start Streamlit in the background
streamlit_process = subprocess.Popen(
    [sys.executable, "-m", "streamlit", "run", "app.py"],
    stdout=subprocess.PIPE,
    stderr=subprocess.STDOUT,
    text=True,
)

# Wait a moment for Streamlit to start
time.sleep(3)

# Create ngrok tunnel
public_url = ngrok.connect(8501)
print(f"\n{'='*50}")
print(f"  Public URL: {public_url}")
print(f"  Local URL:  http://localhost:8501")
print(f"{'='*50}\n")
print("Press Ctrl+C to stop both Streamlit and ngrok...\n")

# Cleanup function
def cleanup(signum=None, frame=None):
    print("\nShutting down...")
    ngrok.kill()
    streamlit_process.terminate()
    streamlit_process.wait()
    print("Done!")
    sys.exit(0)

# Handle Ctrl+C
signal.signal(signal.SIGINT, cleanup)
signal.signal(signal.SIGTERM, cleanup)

# Keep the script running and stream Streamlit output
try:
    while True:
        # Print Streamlit stdout (non-blocking)
        line = streamlit_process.stdout.readline()
        if line:
            print(line, end="")
        
        # Check if Streamlit has exited
        if streamlit_process.poll() is not None:
            print("Streamlit process exited unexpectedly.")
            cleanup()
        
        time.sleep(0.1)
except KeyboardInterrupt:
    cleanup()
