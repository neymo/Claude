from flask import Flask,request
import redis
app=Flask(__name__)
r=redis.Redis(host="redis",port=6379,decode_responses=True)
@app.route("/webhook",methods=["POST"])
def hook():
    d=request.json
    r.xadd("stream:raw",d)
    return {"ok":1}
app.run(host="0.0.0.0",port=5000)
