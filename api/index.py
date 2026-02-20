import os
import time
from flask import Flask, request, jsonify, send_file

app = Flask(__name__)

@app.route('/')
def home():
    html_path = os.path.join(os.path.dirname(__file__), '..', 'index.html')
    return send_file(html_path)

@app.route('/api/index', methods=['POST'])
def replicate_paper():
    data = request.get_json()
    paper = data.get('paper', '').lower().strip()
    dataset = data.get('dataset', '').strip()

    if not paper or not dataset:
        return jsonify({"status": "error", "message": "Please provide both Paper details and Dataset link."})

    # Simulate deep AI agentic processing
    time.sleep(1.8)

    # Dynamic Scientific Routing based on keywords
    if any(word in paper for word in ["covid", "vaccine", "health", "medical", "clinical"]):
        domain = "Clinical Epidemiology"
        orig_stat = "Efficacy: 94.5% (p < 0.001)"
        rep_stat = "Efficacy: 89.2% (p = 0.012)"
        score = "82%"
        gaps = [
            "Dataset variance: Age distribution skewed older in provided sample.",
            "Methodology gap: Missing imputation step for null patient records.",
            "Environment: Original used R (v4.0.2), replica used Python statsmodels."
        ]
    elif any(word in paper for word in ["climate", "carbon", "warming", "weather", "atmosphere"]):
        domain = "Atmospheric Science"
        orig_stat = "Warming Rate: +0.18°C/decade"
        rep_stat = "Warming Rate: +0.15°C/decade"
        score = "88%"
        gaps = [
            "Resolution mismatch: Original paper used 10km grid, dataset provided is 50km.",
            "Algorithm variance: Random Forest hyper-parameters were not explicitly documented.",
            "Anomaly: Slight deviation in sea-surface temperature normalization."
        ]
    elif any(word in paper for word in ["quantum", "physics", "particle", "gravity", "mass"]):
        domain = "Quantum Mechanics"
        orig_stat = "Decay Rate: 2.34e-6 s⁻¹"
        rep_stat = "Decay Rate: 2.39e-6 s⁻¹"
        score = "96%"
        gaps = [
            "Hardware variance: Simulated on standard GPU architecture vs original TPU cluster.",
            "Floating point error: Minor precision loss at 16th decimal place.",
            "Threshold gap: Signal-to-noise filtering algorithm undocumented."
        ]
    else:
        # Generic Data Science Fallback
        domain = "Computational Data Science"
        orig_stat = "Model Accuracy: 91.2% (F1: 0.89)"
        rep_stat = "Model Accuracy: 85.4% (F1: 0.81)"
        score = "74%"
        gaps = [
            "Random Seed: The original paper did not publish their random initialization seed.",
            "Hyperparameters: Batch size and learning rate decay were assumed, not explicitly stated.",
            "Data Leakage: Potential leakage detected in the original cross-validation methodology."
        ]

    return jsonify({
        "status": "success",
        "domain": domain,
        "orig_stat": orig_stat,
        "rep_stat": rep_stat,
        "score": score,
        "gaps": gaps
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)