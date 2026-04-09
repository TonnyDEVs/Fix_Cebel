from flask import Flask, request, jsonify
from flask_cors import CORS
import requests
import urllib.parse
from datetime import datetime

app = Flask(__name__)
CORS(app)

ACCESS_TOKEN = "8/SCPs3NPH8Wk9gvtQOaKx0W56e3M9SvzVAHv/cy+AK+y7Zza21I5ILUrHMQxnhaUe4JJDEsmJJLVJYnvs8a9j65nb5RKYk8ZCjh9YzBHVCxED8m+DutwILBfOhvI8RWCpXNPf1KxHE735HDzTJeagdB04t89/1O/w1cDnyilFU="
GROUP_ID = "C10c4efeb1ebfebbf448fd7cf205fa567"

def send_line(message):
    url = "https://api.line.me/v2/bot/message/push"

    headers = {
        "Authorization": f"Bearer {ACCESS_TOKEN}",
        "Content-Type": "application/json"
    }

    data = {
        "to": GROUP_ID,
        "messages": [
            {
                "type": "text",
                "text": message
            }
        ]
    }

    res = requests.post(url, headers=headers, json=data)
    print(res.text)

# 🔥 เปลี่ยน route ให้ตรงกับ React
@app.route('/api/notify', methods=['POST'])
def notify():
    data = request.json

    name = data['name']
    phone = data['phone']
    address = data['address']
    problem = data['problem']

    map_link = f"https://www.google.com/maps/search/?api=1&query={urllib.parse.quote(address)}"
    now = datetime.now().strftime("%d/%m/%Y %H:%M")

    message = f"""
🚨 แจ้งซ่อมใหม่
⏰ {now}

👤 {name}
📞 {phone}

📍 {address}
🗺 {map_link}

🛠 {problem}
"""

    send_line(message)

    return jsonify({"status": "ok"})


if __name__ == '__main__':
    app.run(port=5001, debug=True)