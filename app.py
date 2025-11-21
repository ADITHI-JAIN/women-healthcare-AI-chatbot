from flask import Flask, render_template, request, jsonify
from logic import chatbot_reply
from datetime import datetime, timedelta

app = Flask(__name__)

# --- Store user data (in memory) ---
user_data = {
    "lmp": None,
    "cycle_length": 28
}

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get", methods=["POST"])
def chat():
    user_message = request.form["msg"].strip().lower()

    # Handle numeric input like "28 days"
    if user_message.replace(" ", "").isdigit() or "day" in user_message:
        try:
            days = int("".join(filter(str.isdigit, user_message)))
            user_data["cycle_length"] = days
            return jsonify({"reply": f"Cycle length updated to {days} days 🌸"})
        except:
            return jsonify({"reply": "⚠️ Please enter a valid number for days."})

    bot_reply = chatbot_reply(user_message, user_data)
    return jsonify({"reply": bot_reply})


@app.route("/update", methods=["POST"])
def update_cycle():
    data = request.get_json()

    # Force conversion to string (important fix)
    lmp = str(data.get("lmp", "")).strip()
    cycle_length = str(data.get("cycle_length", "28")).strip()

    try:
        # Check if LMP is in valid format
        lmp_date = datetime.strptime(lmp, "%Y-%m-%d")
        cycle_length = int(cycle_length)

        # Save updated values
        user_data["lmp"] = lmp
        user_data["cycle_length"] = cycle_length

        # Predict next period
        next_period = lmp_date + timedelta(days=cycle_length)
        next_date_str = next_period.strftime("%d %B %Y")

        return jsonify({
            "message": (
                f"Your period date has been updated successfully 🌸<br>"
                f"Your next period is expected on <b>{next_date_str}</b> 💖"
            )
        })

    except ValueError:
        return jsonify({
            "message": "⚠️ Please enter a valid date in YYYY-MM-DD format (e.g., 2025-10-10)."
        })
    except Exception as e:
        return jsonify({"message": f"⚠️ Something went wrong: {e}"})


if __name__ == "__main__":
    app.run(debug=True)
