from core.stream_client import consume,publish
from core.signal_compressor import compress_signal
def run():
    for _,d in consume("stream:ai","comp","1"):
        publish("stream:trade",compress_signal(d))
if __name__=="__main__": run()
