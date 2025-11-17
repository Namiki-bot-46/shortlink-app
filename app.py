from flask import Flask, redirect, request
import json, os, string, random

app = Flask(__name__)
DATA_FILE = "links.json"

# Load saved short links
def load_data():
    if not os.path.exists(DATA_FILE):
        return {}
    with open(DATA_FILE, "r") as f:
        return json.load(f)

# Save links
def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

# Generate random short code
def generate_code(length=6):
    chars = string.ascii_letters + string.digits
    return ''.join(random.choice(chars) for _ in range(length))

# Create a new short link online
@app.route("/create")
def create():
    long_url = request.args.get("url")
    if not long_url:
        return "Error: Provide a URL like ?url=https://example.com"
    
    data = load_data()
    code = generate_code()
    while code in data:
        code = generate_code()
    
    data[code] = long_url
    save_data(data)
    
    base_url = request.host_url  # Automatically gets your Railway domain
    return f"Short URL: {base_url}{code}"

# Redirect short link to real link
@app.route("/<code>")
def redirect_code(code):
    data = load_data()
    if code in data:
        return redirect(data[code])
    return "Short link not found!"

# Run on Railway
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
