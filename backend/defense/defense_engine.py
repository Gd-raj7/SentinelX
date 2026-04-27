def defend(threat):

    if threat["risk_score"] > 70:

        return {
            "action": "BLOCK ATTACKER IP",
            "status": "DEFENSE ACTIVATED"
        }

    return {
        "action": "MONITOR TRAFFIC",
        "status": "SAFE"
    }