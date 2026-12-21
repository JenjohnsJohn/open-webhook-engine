def decision(history):
    for attempt, status in enumerate(history,1):
        if 200 <= status < 300:
            return "done", 0
        if status != 429 and not 500 <= status < 600:
            return "review", 0
        if attempt >= 4:
            return "exhausted", 0
    return "send", 10 * 2**(len(history)-1) if history else 0
