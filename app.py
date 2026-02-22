from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/donut")
def donut():
    return render_template("donut.html")


@app.route("/aktuell")
def aktuell():
    return render_template("aktuell.html")


@app.route("/donut/planetare-grenzen")
def planetare_grenzen():
    return render_template("planetare_grenzen.html")


@app.route("/donut/soziales-fundament")
def soziales_fundament():
    return render_template("soziales_fundament.html")


@app.route("/donut/partizipativ-transformieren")
def partizipativ_transformieren():
    return render_template("partizipativ_transformieren.html")


@app.route("/donut/vorbilder-schaffen")
def vorbilder_schaffen():
    return render_template("vorbilder_schaffen.html")


if __name__ == "__main__":
    app.run(debug=True)
