from core.stream_client import consume,publish
def run():
    for _,d in consume("stream:trade","claude","1"):
        if float(d["confidence"])>0.6:
            publish("stream:exec",d)
if __name__=="__main__": run()
