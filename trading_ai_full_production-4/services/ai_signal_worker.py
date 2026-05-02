from core.stream_client import consume,publish
from ai_layers.lstm_model import LSTMModel
from ai_layers.xgb_model import XGBModel
l=LSTMModel(); x=XGBModel()
def run():
    for _,d in consume("stream:raw","ai","1"):
        lstm=l.predict([1]*30)
        xgb=x.predict([1])
        publish("stream:ai",{"symbol":d.get("symbol","BTC"),"lstm_dir":lstm["direction"],"xgb_long":xgb["prob_long"],"xgb_short":xgb["prob_short"]})
if __name__=="__main__": run()
