from flask import Flask #Flask catches that request and replies with the response.
from flask_cors import CORS #CORS stamps that reply as allowed.

app = Flask(__name__) # builds your actual Flask server
CORS(app) # hands that exact app server to CORS


@app.route("/")
def home():
    return "Espresso Flask Backend is Running!"

if __name__ == "__main__":
    app.run(debug=True, port=5000) 
    #so this simply means create a enrty point for this particualr file only.