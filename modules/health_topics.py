# modules/health_topics.py
# Enhanced topic-wise responses for Women Health Chatbot 💖

import random

def get_health_reply(message):
    msg = message.lower()

    # --- FITNESS & EXERCISE ---
    if "exercise" in msg or "workout" in msg or "fitness" in msg:
        fitness_responses = [
            "🏃‍♀️ Regular light workouts like yoga, walking, or cycling help balance hormones and improve mood 💪.",
            "🤸 Try stretching, yoga, or Pilates — these boost blood flow and ease period cramps.",
            "💃 Dance for 15–20 minutes a day! It’s not only good cardio but also helps lift your mood instantly.",
            "🧘 Focus on breathing exercises — they improve mental calmness and reduce anxiety before periods.",
            "🚶‍♀️ A brisk 30-minute walk every day keeps your metabolism and mood balanced.",
            "💪 Strength training helps women regulate insulin levels and improve PCOS symptoms naturally.",
            "🩷 Don’t overdo exercise during your periods — light yoga or stretching is enough to stay active.",
            "🌿 Consistency matters more than intensity — move your body every day in some form!",
            "🏋️‍♀️ Try resistance bands — they’re great for toning and hormone balance without gym weights.",
            "🎧 Listen to energizing music during workouts to stay motivated and positive!"
        ]
        return random.choice(fitness_responses)

    # --- SLEEP & REST ---
    elif "sleep" in msg or "insomnia" in msg or "rest" in msg:
        sleep_responses = [
            "💤 Aim for 7–8 hours of restful sleep — it regulates hormones and boosts your energy.",
            "🌙 Avoid caffeine after 6 PM and keep screens away for 30 mins before bed for deeper sleep.",
            "🧘 Practice breathing exercises before bed — they calm your mind and help you sleep faster.",
            "🍵 Try chamomile tea or warm milk before bedtime for relaxation.",
            "🛏️ Create a cozy bedtime routine — dim lights, calm playlist, and gratitude journaling.",
            "😴 Avoid heavy meals before sleep; a light snack like fruit or yogurt is better.",
            "☁️ Poor sleep can affect your mood and period cycle — rest is self-care, not laziness 💕.",
            "🌼 Try setting a consistent sleep schedule, even on weekends — your body will thank you!",
            "🩷 A calm 5-minute meditation can help relax your mind and ease menstrual irritability.",
            "🕯️ Use lavender essential oil — it’s known to reduce anxiety and improve sleep quality."
        ]
        return random.choice(sleep_responses)

    # --- SKIN CARE ---
    elif "skin" in msg or "acne" in msg or "pimple" in msg:
        skin_responses = [
            "✨ Drink 8 glasses of water daily — hydration is the secret to glowing skin!",
            "🍊 Eat foods rich in Vitamin C and E — oranges, nuts, and leafy greens help your skin repair naturally.",
            "🧴 Wash your face twice a day with a gentle cleanser; over-washing can dry your skin.",
            "😌 Avoid touching your face often — it spreads oil and bacteria that cause acne.",
            "🌿 Aloe vera gel or rose water soothes irritation and gives a natural glow 🌸.",
            "🥗 Include zinc and antioxidants in your diet for acne-free, clear skin.",
            "☀️ Use sunscreen daily — even indoors — to protect your skin barrier.",
            "🩷 Hormonal acne is common during periods — avoid oily foods and use mild skincare products.",
            "💧 Sleep well and manage stress; your skin mirrors your inner peace.",
            "🧘 Remember: confidence is the best skincare — take care of your mind and your glow will follow 💕."
        ]
        return random.choice(skin_responses)

    # --- HAIR CARE ---
    elif "hair" in msg or "hair fall" in msg or "dandruff" in msg:
        hair_responses = [
            "💇‍♀️ Oiling twice a week improves blood circulation and reduces hair fall.",
            "🥦 A diet rich in iron and protein keeps your hair shiny and strong.",
            "🌿 Mix coconut oil with curry leaves or aloe vera for a natural hair mask.",
            "💧 Stay hydrated — dehydration often leads to brittle and dry hair.",
            "🍳 Eggs, spinach, and lentils are great for healthy hair growth.",
            "🧴 Avoid excessive heat styling — let your hair breathe naturally.",
            "🌸 Massage your scalp gently — it stimulates follicles and relaxes your mind too!",
            "☀️ Protect your hair from direct sun exposure; UV rays can weaken roots.",
            "🍋 Try natural remedies like lemon juice + yogurt for dandruff control.",
            "💖 Healthy hair starts from a healthy body — eat balanced and stay stress-free."
        ]
        return random.choice(hair_responses)

    # --- HYDRATION ---
    elif "water" in msg or "hydration" in msg or "drink" in msg:
        water_responses = [
            "💧 Drink at least 2–3 liters of water every day — it’s essential for hormone balance.",
            "🥤 Coconut water is amazing for hydration and reducing bloating during periods.",
            "🍉 Add water-rich foods like watermelon, cucumber, and oranges to your diet.",
            "🌸 Keep a cute water bottle near you — it’ll remind you to sip often!",
            "🧃 Herbal teas count too — mint or chamomile tea keeps you refreshed.",
            "💦 Dehydration can cause headaches and fatigue — drink small sips often.",
            "☀️ Warm water in the morning helps detox your body naturally.",
            "🩷 Staying hydrated helps your skin, mood, and cramps — triple win!",
            "🍋 Add lemon or mint leaves to your water for taste and freshness.",
            "🚰 Track your water intake daily — consistency makes a difference!"
        ]
        return random.choice(water_responses)

    # --- IMMUNITY BOOST ---
    elif "immunity" in msg or "immune" in msg:
        immunity_responses = [
            "🍊 Citrus fruits like oranges and lemons are rich in Vitamin C — your immune booster!",
            "🌿 Include turmeric milk daily — curcumin helps fight inflammation and infections.",
            "🍵 Green tea or herbal teas with tulsi are great for natural immunity.",
            "🥦 Eat colorful veggies — the more colors, the stronger your body defense!",
            "💪 Exercise regularly and manage stress — they both affect immunity more than you think.",
            "🌻 Get enough sleep; your body repairs and strengthens itself overnight.",
            "🧄 Garlic, ginger, and black pepper are small immune powerhouses.",
            "☀️ Morning sunlight gives Vitamin D which supports your immune system.",
            "🍎 An apple a day really does help — fiber and antioxidants protect your cells.",
            "💖 Balanced diet + hydration + rest = strong immunity naturally."
        ]
        return random.choice(immunity_responses)

    # --- PERIOD HYGIENE ---
    elif "hygiene" in msg or "clean" in msg or "sanitary" in msg:
        hygiene_responses = [
            "🩸 Change pads every 4–6 hours to prevent infection and odor.",
            "🧴 Always wash your hands before and after changing pads or cups.",
            "🌸 Wear clean, breathable cotton underwear to avoid rashes.",
            "💧 Wash your intimate area with mild water, not harsh soaps.",
            "🚿 Take warm showers to stay fresh and comfortable during your period.",
            "🩷 Dispose used sanitary products properly in covered bins.",
            "🌿 Avoid using scented sprays or douches — they disturb your natural balance.",
            "🧼 Keep an extra pad or tampon handy when you go out.",
            "🩺 If you notice itching or odor, don’t ignore — consult a gynecologist.",
            "💕 Period hygiene is self-care — it’s about feeling clean, confident, and healthy."
        ]
        return random.choice(hygiene_responses)

    # --- MENTAL HEALTH / MOOD ---
        # --- MENTAL HEALTH / MOOD ---
    elif any(word in msg for word in ["mental", "stress", "sad", "anxiety", "depress", "mood", "cry", "lonely", "tired", "emotional"]):
        soothing_responses = [
            "🌸 Take a deep breath… you’re doing your best, and that’s enough 💕. It’s okay to pause, to rest, and to feel.",
            "💗 Hey beautiful, I know some days feel heavier than others — but you’re stronger than what you’re going through. Take it one gentle step at a time.",
            "☕ Sometimes the best therapy is wrapping yourself in a blanket, drinking something warm, and just being kind to yourself for a while.",
            "🫶 You don’t have to be okay all the time. Allow yourself to feel, cry, or rest — healing starts with acceptance 🌿.",
            "💞 Close your eyes, take three deep breaths… you deserve peace, love, and calmness — even on hard days.",
            "🌈 You are not behind in life. You are exactly where you’re meant to be, growing at your own pace 🌷.",
            "🩷 Remember, you’ve made it through tough days before, and you will again. One slow breath at a time, okay?",
            "🌼 Sometimes doing nothing is also healing. Rest is productive. You’re allowed to just *be*.",
            "💫 You are enough — even when you’re tired, quiet, or unsure. The world is softer because you exist 💖.",
            "☀️ The sun will rise again tomorrow, and so will you. Keep going — your story matters 🌻."
        ]
        return random.choice(soothing_responses)

    
      

    # --- FALLBACK ---
    else:
        return None
