from flask import Flask, request, render_template_string
import pandas as pd
import os  # Needed for environment variables

app = Flask(__name__)

# Load CSV and create route dictionary
df = pd.read_csv("railway.csv")

route_dict = {}
for idx, row in df.iterrows():
    origin = row['Originating City']
    terminal = row['Terminal City']
    route_dict[(origin, terminal)] = {
        'Train Name': row['Train Name'],
        'Distance': row['Distance'],
        'Travel Time': row['Travel Time'],
        'Speed': row['Speed']
    }

# Function to get route
def get_route(origin, terminal):
    key = (origin, terminal)
    if key in route_dict:
        info = route_dict[key]
        return f"Train: {info['Train Name']}, Distance: {info['Distance']} km, Travel Time: {info['Travel Time']} mins, Speed: {info['Speed']} km/h"
    else:
        return "Route not found in dataset"

# HTML as a string
html_code = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Railway Route Predictor</title>
</head>
<body>
    <h1>Railway Route Predictor</h1>
    <form method="POST">
        <label for="origin">Originating City:</label>
        <input type="text" id="origin" name="origin" required><br><br>

        <label for="terminal">Terminal City:</label>
        <input type="text" id="terminal" name="terminal" required><br><br>

        <button type="submit">Get Route</button>
    </form>

    <h2>Output:</h2>
    <p>{{ output }}</p>
</body>
</html>
"""

# Home route
@app.route("/", methods=["GET", "POST"])
def home():
    output = ""
    if request.method == "POST":
        origin = request.form.get("origin")
        terminal = request.form.get("terminal")
        output = get_route(origin, terminal)
    return render_template_string(html_code, output=output)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))  # Use Render's assigned port if available
    app.run(host="0.0.0.0", port=port, debug=True)
