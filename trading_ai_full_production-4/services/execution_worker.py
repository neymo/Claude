from core.stream_client import consume
def run():
    for _,d in consume("stream:exec","exec","1"):
        print("EXEC TRADE",d)
if __name__=="__main__": run()
