from flask import Flask, request, jsonify 
import secrets, string


app = Flask(__name__)

@app.route("/health")
def health():
    return {"status": "ok"}



def generate_password(length=16):
    length = max(8, min(length, 64))
    alphabet = string.ascii_letters + string.digits + string.punctuation
    return ''.join(secrets.choice(alphabet) for _ in range(length))


@app.route("/generate")
def generate():
    length = request.args.get("length", 16, type=int)
    pw = generate_password(length)
    return jsonify({"password": pw, "length": length})

@app.route("/check", methods=["POST"])
def check():
    body = request.get_json(silent=True) or {}
    pw = body.get("password","")
    if not pw:
        return jsonify({"error": "No Password"}), 400
    
    score = len(set(pw)) + (len(pw)//4)
    rating  = "Strong" if score >= 8 else "Weak"
    return jsonify({"rating": rating,"score": score})







if __name__ == "__main__":
    app.run(debug=True, port=5000)