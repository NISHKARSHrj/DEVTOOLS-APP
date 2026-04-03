from flask import request, jsonify
from utils import generate_password, calculate_logic
from database import save_to_db, get_all_history, clear_history_db
from flask import render_template

def register_routes(app):
    @app.route("/")
    def home():
        return render_template("/calculate.html")

    # 🔐 Password
    @app.route("/password")
    def password():
        length = request.args.get("length", default=8, type=int)
        return jsonify({
            "password": generate_password(length),
            "length": length
        })

    @app.route("/calculator")
    def calculator():
        return render_template("/calculate.html")

    # 🧠 Calculator
    @app.route("/calculate", methods=["POST"])
    def calculate():
        data = request.get_json()

        num1 = data.get("num1")
        num2 = data.get("num2")
        operation = data.get("operation")

        if not data or num1 is None or num2 is None or operation is None:
            return jsonify({"error": "All fields required"}), 400

        try:
            num1 = float(num1)
            num2 = float(num2)
        except:
            return jsonify({"error": "Invalid numbers"}), 400

        result = calculate_logic(num1, num2, operation)

        if result is None:
            return jsonify({"error": "Invalid operation or divide by zero"}), 400

        # 🔥 Save to DB
        save_to_db(num1, num2, operation, result)

        return jsonify({
            "expression": f"{num1} {operation} {num2}",
            "result": result
        })

    # 📜 History
    @app.route("/history")
    def history():
        data = get_all_history()
        return jsonify({
            "count": len(data),
            "data": data
        })

    # 🗑 Clear History
    @app.route("/history", methods=["DELETE"])
    def clear_history():
        clear_history_db()
        return jsonify({"message": "History cleared"})
    
    @app.route("/count")
    def count():
        data = get_all_history()
        return jsonify({"count": len(data)})