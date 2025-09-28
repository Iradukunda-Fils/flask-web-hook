from flask import Flask, request
import json


app = Flask(__name__)


@app.route("/webhook-callback", methods=["POST"])
def hook():
    data = request.get_json()
    print(data)
    print(data.get("name"))
    
    return {"data": "hello, world".title()}




if __name__ == "__main__":
    app.run()   


