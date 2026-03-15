
from flask import Flask, render_template, request, flash, redirect, url_for
import pandas as pd
import os
from dotenv import load_dotenv

# Load environment variables if they exist
load_dotenv()

app = Flask(__name__)
# Get secret key from environment or use a default (for development only)
app.secret_key = os.getenv("SECRET_KEY", "super_secret_key_default")

DATA_FILE = "food_data.csv"

# Ensure DATA_FILE exists on startup
if not os.path.exists(DATA_FILE):
    # This shouldn't happen if generate_qr.py was run, but it's safe for hosting
    pd.DataFrame(columns=["id", "dinner1", "dinner2"]).to_csv(DATA_FILE, index=False)

def mark_dinner(student_id, dinner_num):
    if not os.path.exists(DATA_FILE):
        return "Database Error"
    
    df = pd.read_csv(DATA_FILE)
    row = df[df["id"] == student_id]

    if row.empty:
        return "Invalid QR Code"

    index = row.index[0]
    column = f"dinner{dinner_num}"

    if df.loc[index, column] == 0:
        df.loc[index, column] = 1
        df.to_csv(DATA_FILE, index=False)
        return f"{'1st' if dinner_num == 1 else '2nd'} time done"
    else:
        return f"{'1st' if dinner_num == 1 else '2nd'} time already done"

@app.route("/", methods=["GET", "POST"])
def index():
    student_id = request.args.get("id")
    
    if request.method == "POST":
        form_student_id = request.form.get("qr", "").strip()
        dinner_num = request.form.get("dinner_num")
        
        if dinner_num and form_student_id:
            # Action when clicking the 1st/2nd dinner button
            message = mark_dinner(form_student_id, int(dinner_num))
            flash(message)
            return redirect(url_for("index"))
        elif form_student_id:
            # Action when scanning/typing ID (show buttons)
            return redirect(url_for("index", id=form_student_id))

    return render_template("index.html", student_id=student_id)

@app.route("/scan/<student_id>")
def scan(student_id):
    # Direct scan from phone now just opens the page with the ID ready
    return redirect(url_for("index", id=student_id))


if __name__ == "__main__":
    import socket
    hostname = socket.gethostname()
    local_ip = socket.gethostbyname(hostname)
    port = int(os.environ.get("PORT", 5000))
    
    print("\n" + "="*50)
    print(f"SCANNER APP RUNNING")
    print(f"On this computer: http://127.0.0.1:{port}")
    print(f"On your phone:    http://{local_ip}:{port}")
    print("="*50 + "\n")
    
    app.run(debug=True, host="0.0.0.0", port=port)
