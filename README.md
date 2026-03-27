# Adaptive RF-LiFi Communication Simulator

This project is a Python-based simulation of an adaptive communication framework for Smart City IoT networks. It dynamically chooses between Radio Frequency (RF) and Light Fidelity (LiFi) communication depending on real-time contextual awareness, such as line-of-sight, network congestion, energy levels, and data priority.

## Architecture

The simulator is composed of several independent modules:
- `context_generator.py`: Generates randomized attributes for hundreds of IoT devices.
- `decision_engine.py`: Encapsulates the core business logic, executing rules to switch contexts intelligently.
- `performance_metrics.py`: Mathematical models providing simulated latency, throughput, and energy values.
- `device_simulator.py`: Orchestrator that generates simulation data comparing static and adaptive strategies.
- `visualization.py`: Contains Plotly graphing logic to visualize simulator outputs.
- `dashboard.py`: A Streamlit web application providing sliders, toggles, and charts to interact with the models.

## Installation

Ensure you have Python 3.8+ installed.

1. Navigate to the project directory:
   ```bash
   cd adaptive_rf_lifi_simulator
   ```

2. Install the necessary dependencies (we recommend using a virtual environment):
   ```bash
   pip install -r requirements.txt
   ```

## Usage

To start the interactive frontend dashboard:

```bash
streamlit run dashboard.py
```
##  Author

**Nishu Kumari**

* 📧 Email: [kumarinishu407@gmail.com](mailto:kumarinishu407@gmail.com)
* 🔗 ORCID: [https://orcid.org/0009-0009-8145-7195](https://orcid.org/0009-0009-8145-7195)
* 💻 GitHub: [https://github.com/Nishu-06](https://github.com/Nishu-06)

---

This will launch a local web server (typically running on `localhost:8501`). Open this address in your browser to interact with the Single Device Tester and to run large scale (100-1000 node) city-wide simulations.
