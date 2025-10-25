from flask import Flask,render_template
app = Flask(__name__)

@app.route("/")
def main():
    return render_template("main.html")

@app.route("/home")
def home():
    return render_template("home.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/message")
def message():
    return render_template("message.html")

if __name__=="__main__":
    app.run(host = "0.0.0.0",port = 8000,debug=True)

if __name__=="__home__":
    app.run(host = "0.0.0.0",port = 8000,debug=True)

if __name__=="__about__":
    app.run(host = "0.0.0.0",port = 8000,debug=True)

if __name__=="__Message__":
    app.run(host = "0.0.0.0",port = 8000,debug=True)