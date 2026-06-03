from flask import flask


app= Flask(__name__)
APIKEY="ABCDSECRETKEY"
@app.route("/")

def hello():
    return "HELLO"

if __name__ == "__main__":
    app.run(host="0.0.0.0",port=8080)