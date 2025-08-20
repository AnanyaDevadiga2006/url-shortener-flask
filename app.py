from flask import Flask, request, redirect, render_template, url_for
import random
import string

app = Flask(__name__)

# Dictionary to store short -> long URL mapping
url_map = {}

def generate_code(length=6):
    """Generate random short code"""
    chars = string.ascii_letters + string.digits
    return ''.join(random.choice(chars) for _ in range(length))

@app.route("/", methods=["GET", "POST"])
def index():
    short_url = None
    if request.method == "POST":
        long_url = request.form["long_url"]
        code = generate_code()
        url_map[code] = long_url
        short_url = request.host_url + code
    return render_template("index.html", short_url=short_url)

@app.route("/<code>")
def redirect_url(code):
    long_url = url_map.get(code)
    if long_url:
        return redirect(long_url)
    return "❌ Invalid Short URL", 404

if __name__ == "__main__":
    app.run(debug=True)
