from datetime import datetime, timedelta
from modules.health_topics import get_health_reply   # from Strategy 1
import random

def chatbot_reply(message, user_data=None):
    msg = message.lower()

    # --- Basic greetings ---
    if any(word in msg for word in ["hi", "hello", "hey"]):
        greetings = [
            "Hello 💕! I'm your Women Health Assistant. How are you feeling today?",
            "Hi there 🌸! You can ask about your cycle, diet, cramps, or health tips.",
            "Hey beautiful 💗! How can I help you today — period, diet, or fitness?"
        ]
        return random.choice(greetings)

    # --- Period prediction ---
    elif "next period" in msg or "predict" in msg or msg.strip() == "period":
        if user_data and user_data.get("lmp"):
            try:
                lmp = datetime.strptime(user_data["lmp"], "%Y-%m-%d")
                cycle_length = int(user_data.get("cycle_length", 28))
                next_period = lmp + timedelta(days=cycle_length)

                responses = [
                    f"🌸 Your next period is expected on *{next_period.strftime('%d %B %Y')}*.",
                    f"💖 Based on your data, your next cycle might begin on *{next_period.strftime('%d %B %Y')}*.",
                    f"🩷 Expect your next period around *{next_period.strftime('%d %B %Y')}* — stay prepared and take care!"
                ]
                return random.choice(responses)

            except Exception:
                return "⚠ There seems to be an issue with your stored data. Please update your period info again."
        else:
            return "Please update your last period date and cycle length below 👇"

    # --- Diet Plans ---
    elif "diet" in msg or "food" in msg or "nutrition" in msg:
        diet_responses = [
            "🥗 Eat fruits like bananas & oranges, and include iron-rich foods like spinach and dates.",
            "🍎 Keep your meals light yet nutritious. Avoid caffeine and processed foods!",
            "🍱 Balanced meals help: carbs + protein + veggies + hydration 💧.",
            "🥛 Add yogurt or buttermilk daily for digestion and gut health."
        ]
        return random.choice(diet_responses)

    # --- PCOD / PCOS guidance ---
    elif "pcod" in msg or "pcos" in msg:
        pcos_responses = [
            "💗 PCOD/PCOS care: eat low-sugar foods, stay active 30 min daily, sleep well 💤.",
            "🌿 Try adding flax seeds and spearmint tea — they help with hormonal balance.",
            "🏃 Regular exercise and avoiding processed sugar can really improve PCOS symptoms."
        ]
        return random.choice(pcos_responses)

    # --- Relief during cramps ---
    elif "cramp" in msg or "pain" in msg or "relief" in msg:
        cramp_responses = [
            "🌼 Use a heating pad and stay hydrated — helps ease the cramps.",
            "🤸 Light stretching or yoga (child’s pose) works wonders for period pain.",
            "🍫 Dark chocolate and warm tea can comfort your body and mood.",
            "💆 Gently massage your abdomen and rest well — your body needs care."
        ]
        return random.choice(cramp_responses)

    # --- Mental Health / Mood ---
    elif "mood" in msg or "stress" in msg or "sad" in msg or "anxiety" in msg:
        mood_responses = [
            "💞 It’s okay to feel off during your cycle. Try these:\n🧘 Practice breathing or meditation.\n🎶 Listen to calm music.\n☀ Take a short walk outside.\n👭 Talk to a friend.\nRemember: your emotions are valid 💕",
            "🫶 Breathe. Take a few minutes to stretch or write your feelings. You’re stronger than you think 💗",
            "💗 Your mood matters! Rest, eat well, and treat yourself kindly today 🌷"
        ]
        return random.choice(mood_responses)

    # --- Update LMP / Cycle Info ---
    elif "update" in msg or "period date" in msg or "set date" in msg:
        return "Okay! Please enter your last period date (YYYY-MM-DD) and your cycle length (in days) below 🩷"

    # --- General Health Tips ---
    elif "tips" in msg or "health" in msg:
        health_tips = [
            "🩷 Drink plenty of water 💧, sleep well 💤, and stay positive 🌸.",
            "🌿 Stay consistent with your meals, sleep, and water intake for hormonal balance.",
            "💪 Exercise regularly, eat clean, and remember — rest is also productive 💗."
        ]
        return random.choice(health_tips)

    # --- Other healthcare topics (fitness, skin, sleep, etc.) ---
    health_reply = get_health_reply(message)
    if health_reply:
        return health_reply

    # --- Default fallback ---
    else:
        fallbacks = [
            "I'm not sure about that 💬 You can ask me things like diet, PCOD, or cramps relief 🌿",
            "Hmm, I didn’t get that. Try asking me about your period, diet, or health tips 💕",
            "Sorry, I couldn’t understand that! You can ask: 'Predict my next period' or 'Give me health tips' 🌸"
        ]
        return random.choice(fallbacks)