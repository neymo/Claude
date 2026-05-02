import redis
r = redis.Redis(host="redis", port=6379, decode_responses=True)
def publish(stream,data): r.xadd(stream,data)
def consume(stream,group,consumer):
    try: r.xgroup_create(stream,group,id="0",mkstream=True)
    except: pass
    while True:
        msgs=r.xreadgroup(group,consumer,{stream:">"},count=1,block=5000)
        if not msgs: continue
        for _,entries in msgs:
            for mid,data in entries:
                yield mid,data
                r.xack(stream,group,mid)
