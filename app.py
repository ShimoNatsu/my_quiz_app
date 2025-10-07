from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def quiz():
    return render_template("index.html")

@app.route("/answer", methods=["POST"])
def answer():
    user_answer = request.form["answer"]
    correct = "富士山"
    if user_answer == correct:
        result = "正解！🎉"
    else:
        result = f"残念！正解は {correct} でした。"
    return render_template("result.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
