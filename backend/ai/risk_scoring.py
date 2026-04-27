# Risk Scoring Engine
"""
Module for calculating risk scores based on various security factors.
Combines attack path analysis, anomaly detection, and other metrics.
"""
from typing import Dict, Any, List
from backend.config.settings import RISK_WEIGHTS


def calculate_risk_score(
    path_length: int,
    compromised_nodes: List[str],
    anomaly_score: float = 0.0
) -> Dict[str, Any]:
    """
    Calculate comprehensive risk score for a security incident.

    Args:
        path_length: Length of the attack path
        compromised_nodes: List of compromised nodes
        anomaly_score: Anomaly detection score (from -1 to 1, negative = anomaly)

    Returns:
        Dict with risk score and breakdown
    """
    # Base risk from path length
    path_risk = path_length * RISK_WEIGHTS["path_length"]

    # Risk from number of compromised nodes
    node_risk = len(compromised_nodes) * RISK_WEIGHTS["compromised_nodes"]

    # Risk from anomaly detection (convert to positive scale)
    # anomaly_score is negative for anomalies, so we invert it
    anomaly_risk = max(0, -anomaly_score * RISK_WEIGHTS["anomaly_score"])

    # Total risk score
    total_risk = path_risk + node_risk + anomaly_risk

    # Cap at 100
    total_risk = min(total_risk, 100)

    # Determine risk level
    risk_level = get_risk_level(total_risk)

    return {
        "total_score": round(total_risk, 2),
        "risk_level": risk_level,
        "breakdown": {
            "path_risk": round(path_risk, 2),
            "node_risk": round(node_risk, 2),
            "anomaly_risk": round(anomaly_risk, 2)
        },
        "factors": {
            "path_length": path_length,
            "compromised_nodes_count": len(compromised_nodes),
            "anomaly_score": anomaly_score
        }
    }


def get_risk_level(score: float) -> str:
    """
    Determine risk level based on score.

    Args:
        score: Risk score (0-100)

    Returns:
        str: Risk level
    """
    if score >= 80:
        return "CRITICAL"
    elif score >= 60:
        return "HIGH"
    elif score >= 40:
        return "MEDIUM"
    elif score >= 20:
        return "LOW"
    else:
        return "MINIMAL"


def calculate_attack_risk(attack_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Calculate risk for an attack scenario.

    Args:
        attack_data: Attack simulation data

    Returns:
        Risk assessment
    """
    path_length = len(attack_data.get("attack_path", []))
    compromised_nodes = attack_data.get("compromised_nodes", [])

    # For now, assume no anomaly score; can be enhanced later
    anomaly_score = 0.0

    return calculate_risk_score(path_length, compromised_nodes, anomaly_score)


def assess_network_risk(network_metrics: Dict[str, Any]) -> Dict[str, Any]:
    """
    Assess overall network risk based on various metrics.

    Args:
        network_metrics: Network performance and security metrics

    Returns:
        Network risk assessment
    """
    # This is a simplified assessment
    # In a real system, this would consider multiple factors

    risk_factors = {
        "active_connections": network_metrics.get("active_connections", 0),
        "failed_auth_attempts": network_metrics.get("failed_auth_attempts", 0),
        "unusual_traffic_patterns": network_metrics.get("unusual_traffic_patterns", 0)
    }

    # Simple risk calculation
    total_risk = sum(risk_factors.values()) * 2  # Arbitrary multiplier
    total_risk = min(total_risk, 100)

    return {
        "network_risk_score": round(total_risk, 2),
        "risk_level": get_risk_level(total_risk),
        "risk_factors": risk_factors
    }