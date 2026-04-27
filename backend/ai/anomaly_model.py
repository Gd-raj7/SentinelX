# AI Anomaly Detection Model
"""
Module for anomaly detection using machine learning.
Implements Isolation Forest for detecting network traffic anomalies.
"""
import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler
from typing import Dict, Any, List, Optional
from backend.config.settings import SAMPLE_DATA_PATH, THREAT_THRESHOLD


class AnomalyDetector:
    """
    Anomaly detection model using Isolation Forest.
    """

    def __init__(self):
        self.model: Optional[IsolationForest] = None
        self.scaler: Optional[StandardScaler] = None
        self.feature_columns = ['packet_rate', 'login_attempts', 'failed_requests', 'data_transfer_mb']
        self.is_trained = False

    def load_training_data(self) -> pd.DataFrame:
        """
        Load and prepare training data from CSV.

        Returns:
            DataFrame with training data
        """
        try:
            # For demo purposes, generate synthetic data if file doesn't exist or is empty
            data = self._generate_synthetic_data()
            return data
        except Exception as e:
            print(f"Error loading data: {e}")
            # Fallback to synthetic data
            return self._generate_synthetic_data()

    def _generate_synthetic_data(self, n_samples: int = 1000) -> pd.DataFrame:
        """
        Generate synthetic network traffic data for training.

        Args:
            n_samples: Number of samples to generate

        Returns:
            DataFrame with synthetic data
        """
        np.random.seed(42)

        # Normal traffic patterns (tight distribution)
        normal_data = {
            'packet_rate': np.random.normal(100, 10, n_samples//2),  # Tighter normal distribution
            'login_attempts': np.random.normal(5, 1, n_samples//2),
            'failed_requests': np.random.normal(10, 3, n_samples//2),
            'data_transfer_mb': np.random.normal(50, 8, n_samples//2)
        }

        # Anomalous traffic patterns (more extreme values)
        anomaly_data = {
            'packet_rate': np.random.normal(800, 200, n_samples//2),  # Much higher for anomalies
            'login_attempts': np.random.normal(100, 30, n_samples//2),
            'failed_requests': np.random.normal(200, 50, n_samples//2),
            'data_transfer_mb': np.random.normal(400, 100, n_samples//2)
        }

        # Combine and label
        normal_df = pd.DataFrame(normal_data)
        normal_df['is_anomaly'] = 0

        anomaly_df = pd.DataFrame(anomaly_data)
        anomaly_df['is_anomaly'] = 1

        combined_df = pd.concat([normal_df, anomaly_df], ignore_index=True)
        return combined_df

    def train_model(self) -> bool:
        """
        Train the Isolation Forest model.

        Returns:
            bool: True if training successful
        """
        try:
            data = self.load_training_data()

            # Prepare features
            X = data[self.feature_columns]

            # Scale features
            self.scaler = StandardScaler()
            X_scaled = self.scaler.fit_transform(X)

            # Train Isolation Forest
            # contamination is the proportion of outliers in the data set
            self.model = IsolationForest(
                n_estimators=100,
                contamination=0.3,  # Increased to 30% to better detect anomalies
                random_state=42
            )

            self.model.fit(X_scaled)
            self.is_trained = True

            return True

        except Exception as e:
            print(f"Error training model: {e}")
            return False

    def detect_anomaly(self, traffic_data: Dict[str, float]) -> Dict[str, Any]:
        """
        Detect anomalies in network traffic data.

        Args:
            traffic_data: Dict with traffic metrics

        Returns:
            Dict with detection results
        """
        if not self.is_trained:
            self.train_model()

        if not self.model or not self.scaler:
            return {
                "status": "ERROR",
                "message": "Model not trained",
                "severity": "UNKNOWN"
            }

        try:
            # Extract features
            features = []
            for col in self.feature_columns:
                value = traffic_data.get(col, 0)
                features.append(value)

            # Scale features
            features_scaled = self.scaler.transform([features])

            # Predict anomaly
            prediction = self.model.predict(features_scaled)[0]

            # Get anomaly score (negative = anomaly)
            score = self.model.decision_function(features_scaled)[0]

            # Determine status
            is_anomaly = prediction == -1
            status = "ANOMALY DETECTED" if is_anomaly else "NORMAL"
            severity = "HIGH" if is_anomaly else "LOW"

            # Calculate confidence (higher absolute score = more confident)
            confidence = abs(score)

            # Generate explanation
            explanation = self._generate_explanation(traffic_data, is_anomaly)

            return {
                "status": status,
                "severity": severity,
                "anomaly_score": float(score),
                "confidence": confidence,
                "explanation": explanation
            }

        except Exception as e:
            return {
                "status": "ERROR",
                "message": f"Detection failed: {str(e)}",
                "severity": "UNKNOWN"
            }

    def _generate_explanation(self, traffic_data: Dict[str, float], is_anomaly: bool) -> str:
        """
        Generate human-readable explanation for the anomaly detection.

        Args:
            traffic_data: Traffic metrics
            is_anomaly: Whether anomaly was detected

        Returns:
            str: Explanation text
        """
        if not is_anomaly:
            return "Traffic patterns appear normal."

        explanations = []

        packet_rate = traffic_data.get('packet_rate', 0)
        login_attempts = traffic_data.get('login_attempts', 0)
        failed_requests = traffic_data.get('failed_requests', 0)
        data_transfer = traffic_data.get('data_transfer_mb', 0)

        if packet_rate > 200:
            explanations.append("high packet rate")
        if login_attempts > 20:
            explanations.append("abnormal login attempts")
        if failed_requests > 50:
            explanations.append("high number of failed requests")
        if data_transfer > 150:
            explanations.append("unusual data transfer volume")

        if explanations:
            reason = ", ".join(explanations)
            return f"{reason.capitalize()} indicate a possible cyber attack."
        else:
            return "Unusual traffic patterns detected."


# Global instance
anomaly_detector = AnomalyDetector()


def detect_anomaly(traffic_data: Dict[str, float]) -> Dict[str, Any]:
    """
    Convenience function to detect anomalies.

    Args:
        traffic_data: Traffic metrics

    Returns:
        Detection results
    """
    return anomaly_detector.detect_anomaly(traffic_data)