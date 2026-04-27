# SentinelX

**AI-Powered Cyber Defense Simulation Platform**

SentinelX is an advanced cybersecurity platform that monitors network activity, detects anomalies using machine learning, simulates cyber attacks, and provides actionable defense recommendations. Built as a hackathon prototype to demonstrate how AI can enhance enterprise and defense network security.

## Features

- **Network Topology Modeling**: Represent enterprise networks using NetworkX graphs
- **Attack Simulation**: Generate realistic cyber attack scenarios with attack paths
- **AI Anomaly Detection**: Machine learning-based detection using Isolation Forest
- **Risk Scoring Engine**: Comprehensive risk assessment combining multiple factors
- **REST API**: FastAPI-based backend with interactive documentation

## Architecture

```
SentinelX/
├── backend/
│   ├── api/
│   │   └── server.py              # FastAPI server with endpoints
│   ├── simulation/
│   │   ├── network_model.py       # Network topology using NetworkX
│   │   └── attack_simulator.py    # Attack path generation
│   ├── ai/
│   │   ├── anomaly_model.py       # ML anomaly detection
│   │   └── risk_scoring.py        # Risk assessment engine
│   ├── config/
│   │   └── settings.py            # Configuration constants
│   └── data/
│       └── sample_network_logs.csv # Sample network data
├── requirements.txt                # Python dependencies
└── README.md
```

## Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd SentinelX
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the backend**
   ```bash
   uvicorn backend.api.server:app --reload
   ```

4. **Access the API**
   - API Documentation: http://localhost:8000/docs
   - Interactive API: http://localhost:8000/redoc

## API Endpoints

### Core Endpoints

- `GET /` - API root information
- `GET /health` - Health check
- `GET /network` - Network topology data
- `GET /simulate_attack` - Simulate cyber attack
- `POST /analyze_traffic` - Analyze traffic for anomalies

### Additional Endpoints

- `GET /network_risk` - Overall network risk assessment
- `GET /attack_scenarios/{count}` - Generate multiple attack scenarios
- `GET /docs` - API documentation with examples

## Example API Usage

### Get Network Topology
```bash
curl http://localhost:8000/network
```

Response:
```json
{
  "nodes": [
    {"id": "Internet", "type": "external"},
    {"id": "Firewall", "type": "security"},
    {"id": "Web Server", "type": "server"}
  ],
  "connections": [
    ["Internet", "Firewall"],
    ["Firewall", "Web Server"]
  ]
}
```

### Simulate Attack
```bash
curl http://localhost:8000/simulate_attack
```

Response:
```json
{
  "attack_path": ["Internet", "Firewall", "Web Server", "API Server"],
  "compromised_nodes": ["Firewall", "Web Server", "API Server"],
  "target_node": "API Server",
  "risk_assessment": {
    "total_score": 85.0,
    "risk_level": "HIGH",
    "breakdown": {
      "path_risk": 40.0,
      "node_risk": 15.0,
      "anomaly_risk": 30.0
    }
  }
}
```

### Analyze Traffic
```bash
curl -X POST http://localhost:8000/analyze_traffic \
  -H "Content-Type: application/json" \
  -d '{
    "packet_rate": 500,
    "login_attempts": 50,
    "failed_requests": 100,
    "data_transfer_mb": 200
  }'
```

Response:
```json
{
  "analysis": {
    "status": "ANOMALY DETECTED",
    "severity": "HIGH",
    "anomaly_score": -0.85,
    "confidence": 0.85,
    "explanation": "High packet rate, abnormal login attempts, high number of failed requests indicate a possible cyber attack."
  },
  "input_data": {
    "packet_rate": 500,
    "login_attempts": 50,
    "failed_requests": 100,
    "data_transfer_mb": 200
  }
}
```

## Technology Stack

- **Backend**: FastAPI (Python async web framework)
- **Graph Processing**: NetworkX (network analysis)
- **Machine Learning**: Scikit-learn (Isolation Forest)
- **Data Processing**: Pandas, NumPy
- **API Documentation**: Automatic OpenAPI/Swagger

## Development

### Project Structure Details

- **network_model.py**: Creates directed graphs representing network topology
- **attack_simulator.py**: Generates attack paths using graph algorithms
- **anomaly_model.py**: Trains and uses Isolation Forest for anomaly detection
- **risk_scoring.py**: Combines multiple factors for comprehensive risk assessment
- **server.py**: REST API endpoints with Pydantic models for validation

### Adding New Features

1. Extend network topology in `settings.py`
2. Add new ML models in the `ai/` directory
3. Create new endpoints in `server.py`
4. Update risk scoring logic as needed

## License

This project is developed for educational and demonstration purposes as part of a cybersecurity hackathon.
