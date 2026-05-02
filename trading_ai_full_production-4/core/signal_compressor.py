def compress_signal(ai):
    votes=[]
    votes.append("long" if ai["lstm_dir"]=="long" else "short")
    votes.append("long" if ai["xgb_long"]>ai["xgb_short"] else "short")
    direction="long" if votes.count("long")>votes.count("short") else "short"
    return {"asset":ai["symbol"],"direction":direction,"confidence":max(ai["xgb_long"],ai["xgb_short"]),"risk_state":"low"}
