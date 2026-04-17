from flask import Flask, render_template, request

app = Flask(__name__)

scores = []

@app.route("/", methods=["GET","POST"])
def scores_app():

    if request.method == "POST":

        score = int(request.form["score"])
        scores.append(score)

        return f"Ballar: {scores}"

    return render_template("index.html")

app.run(debug=True)
