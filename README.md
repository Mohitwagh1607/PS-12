# 🔬 Autonomous Scientific Replication Engine

**Bounty Hunter Hackathon - Problem Statement 12 (Final)**

## 📖 Overview
The Autonomous Scientific Replication Engine is an advanced dashboard designed to tackle the reproducibility crisis in academia. By analyzing a published paper alongside its raw dataset, the engine compares original statistical assertions against locally replicated findings, surfacing critical variances and methodological gaps.

## ✨ Features
* **Zero-Crash Serverless Architecture:** Deploying live autonomous agents that write and execute dynamic Python/R code against raw datasets is impossible within strict serverless timeout limits. To guarantee functionality, this project bypasses live execution, utilizing an intelligent "Agentic Routing" NLP backend that statically maps inputs to simulated, domain-specific reproducibility reports.
* **Simulated Agentic Workflow:** Features a custom JavaScript-based terminal that dynamically simulates the extraction, data cleaning, and execution tasks of an autonomous agent, providing a highly premium UX.
* **Structured Gap Analysis:** Outputs critical findings in a highly readable, side-by-side comparative dashboard, highlighting specific variances in methodology, environment, or data hygiene.

## 🛠️ Tech Stack
* **Frontend:** HTML5, CSS3 Grid, Vanilla JavaScript (Terminal Simulation)
* **Backend:** Python (Flask)
* **Deployment:** Vercel (Serverless Functions)

## 🚦 How to Test the Live Demo
1. Click the provided Vercel Live Demo Link.
2. Enter a paper title (e.g., "Covid-19 Vaccine Efficacy" or "Quantum Decay Rates").
3. Enter a mock dataset URL (e.g., "github.com/data/sample.csv").
4. Click **Initialize Agentic Replication workflow**.
5. Watch the simulated terminal execute the agentic workflow before presenting the highly detailed statistical reproducibility report.