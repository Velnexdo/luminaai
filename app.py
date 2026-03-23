from flask import Flask, render_template, request, jsonify
import random
import re
import math

app = Flask(__name__)

# 😂 JOKES
jokes = [
"😂 Why did AI break up? Too many mixed signals!",
"😂 Programmer: I love debugging. Also programmer: cries.",
"😂 I told my computer a joke… it didn’t laugh 🤖",
"😂 Why was Python sad? Too many indent issues!",
"😂 Why don’t hackers like nature? Too many bugs 🐛"
] + [f"😂 Lumina Joke #{i}: System humor 🤖" for i in range(1,101)]

# 🧠 MEMORY
user_memory = {}
chat_memory = []

# 🧠 KNOWLEDGE
knowledge = {
"hi":"Hello 👋 I am LuminaAI",
"hello":"Hey 😄",
"hey":"Yo 👋",
"good morning":"Good morning ☀️",
"good night":"Good night 🌙",

"how are you":"I'm doing great 😄",
"i am sad":"Hey... I'm here 💙 things will get better",
"i am happy":"That's awesome 😄",

"what is ai":"AI means Artificial Intelligence 🤖",
"are you human":"Nope 😄 I'm an AI",

"what is roblox":"Roblox is a gaming platform 🎮",
"what is cityhaven":"Cityhaven RP is a roleplay game 🌆",

"motivate me":"Keep grinding 💪 success is coming!",

"what is pi":"3.14159 😎",
}

# 🧮 MATH
def solve_math(msg):
    try:
        msg = msg.lower()
        msg = msg.replace("plus","+").replace("minus","-")
        msg = msg.replace("into","*").replace("divide","/")

        percent = re.search(r'(\d+)% of (\d+)', msg)
        if percent:
            return str((float(percent.group(1))/100)*float(percent.group(2)))

        expr = re.sub(r'[^0-9+\-*/(). ]','',msg)
        if expr.strip():
            return str(eval(expr))
    except:
        return None
    return None

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    msg = request.get_json()["message"].lower()
    chat_memory.append(msg)

    # 🧠 NAME DETECTION
    patterns = [r"my name is (\w+)", r"i am (\w+)", r"im (\w+)"]
    for p in patterns:
        match = re.search(p, msg)
        if match:
            name = match.group(1).capitalize()
            user_memory["name"] = name
            return jsonify({"reply": f"Hey {name} 😄 nice to meet you!"})

    # 🧠 RECALL NAME
    if "what is my name" in msg or "who am i" in msg:
        if "name" in user_memory:
            return jsonify({"reply": f"You are {user_memory['name']} 😎"})
        else:
            return jsonify({"reply": "I don't know your name yet 😅"})

    # 👤 PERSONAL GREETING
    if "hi" in msg or "hello" in msg:
        if "name" in user_memory:
            return jsonify({"reply": f"Hello {user_memory['name']} 👋"})

    # 😊 MOOD DETECTION
    if any(w in msg for w in ["sad","depressed","upset"]):
        return jsonify({"reply": "Hey... I'm here 💙 things will get better"})
    if any(w in msg for w in ["happy","excited"]):
        return jsonify({"reply": "That's awesome 😄 keep that energy!"})

    # 🧮 MATH
    result = solve_math(msg)
    if result:
        return jsonify({"reply": f"🧮 Answer: {result}"})

    # 😂 JOKES
    if "joke" in msg:
        return jsonify({"reply": random.choice(jokes)})

    # 🎮 COMMANDS
    if msg == "/help":
        return jsonify({"reply": "Commands: /help, /joke, /motivate"})
    if msg == "/motivate":
        return jsonify({"reply": "You got this 💪🔥"})

    # 🧠 KNOWLEDGE
    if msg in knowledge:
        return jsonify({"reply": knowledge[msg]})
    for key in knowledge:
        if key in msg:
            return jsonify({"reply": knowledge[key]})

    # 🧠 MEMORY (likes)
    if "i like" in msg:
        user_memory["like"] = msg.split("i like")[-1]
        return jsonify({"reply": "Nice 😎 I’ll remember that!"})

    if "what do i like" in msg:
        if "like" in user_memory:
            return jsonify({"reply": f"You like {user_memory['like']} 😄"})
        else:
            return jsonify({"reply": "I don’t know yet 😅"})

    # 🔥 XP SYSTEM
    user_memory["xp"] = user_memory.get("xp",0) + 5
    level = user_memory["xp"] // 50

    # 🤖 SMART FALLBACK
    return jsonify({
        "reply": random.choice([
            f"Level {level} 😎 Interesting... tell me more!",
            f"Hmm 🤔 I see what you mean",
            f"That sounds cool 🔥",
            f"Can you explain more?"
        ])
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)