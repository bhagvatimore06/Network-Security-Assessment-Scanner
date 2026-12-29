def analyze_risk(results):
    for item in results:
        port = item["port"]
        state = item["state"]

        if state == "filtered":
            risk = "Unknown"
        elif port in [21, 23]:
            risk = "High"
        elif port in [135, 139, 445]:
            risk = "Medium"
        elif state == "open":
            risk = "Low"
        else:
            risk = "Informational"

        item["risk"] = risk

    return results