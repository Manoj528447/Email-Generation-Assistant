# 📧 Email Generation Assistant

## 🚀 Overview

This project is an **Email Generation Assistant** that generates professional emails based on structured user inputs using **Local LLMs (Ollama)**.

The system takes:

* **Intent** → Purpose of the email
* **Key Facts** → Important points to include
* **Tone** → Style (formal, casual, urgent, empathetic)

It uses **advanced prompt engineering** and evaluates output quality using **custom metrics**.

---

## 🎯 Features

* ✨ Generates structured, professional emails
* 🧠 Uses **Few-shot + Role-based Prompting**
* ⚡ Runs completely **offline (local LLMs via Ollama)**
* 📊 Custom evaluation system with 3 metrics:

  * Fact Recall
  * Tone Accuracy (LLM-as-a-Judge)
  * Conciseness
* 🔍 Model comparison (phi3 vs tinyllama)

---

## 🛠️ Tech Stack

* Python
* Ollama (Local LLMs)
* Requests library

---

## 📁 Project Structure

```
email-generation-assistant/
│
├── app.py                 # CLI app for generating emails
├── main.py                # Model interaction logic
├── utils.py               # Prompt template + helper functions
├── evaluation.py          # Custom metrics implementation
├── run_evaluation.py      # Runs evaluation on test scenarios
├── test_data.py           # 10 test scenarios + reference emails
├── results.csv            # Evaluation output
├── requirements.txt       # Dependencies
└── README.md
```

---

## ⚙️ Setup Instructions

### 1. Clone Repository

```bash
git clone <your-repo-link>
cd email-generation-assistant
```

---

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 3. Install Ollama

Download and install Ollama:

👉 https://ollama.com

---

### 4. Pull Required Models

```bash
ollama pull phi3
ollama pull tinyllama
```

---

## ▶️ How to Run

### Run Email Generator

```bash
python app.py
```

You will be prompted to enter:

* Intent
* Key facts
* Tone

---

### Run Evaluation

```bash
python run_evaluation.py
```

This will:

* Run 10 test scenarios
* Evaluate using 3 custom metrics
* Compare two models (phi3 vs tinyllama)
* Generate `results.csv`

---

## 📊 Evaluation Metrics

### 1. Fact Recall

Measures how many input facts are included in the generated email.

### 2. Tone Accuracy

Uses an LLM (phi3) to evaluate tone correctness.

### 3. Conciseness

Evaluates whether the email stays within length limits.

---

## 🤖 Models Used

* **Model A:** phi3 (Primary model)
* **Model B:** tinyllama (Baseline model)

---

## 📈 Results Summary

| Metric      | phi3 | tinyllama |
| ----------- | ---- | --------- |
| Fact Recall | 0.97 | 0.70      |
| Tone Score  | 0.50 | 0.50      |
| Conciseness | 1.00 | 0.64      |

👉 phi3 performs significantly better in fact inclusion and conciseness.

---

## 🧠 Key Learnings

* Prompt engineering greatly impacts output quality
* Smaller models struggle with instruction-following
* LLM-as-a-Judge works but has limitations with small models

---

## 📌 Notes

* Runs completely offline (no API keys required)
* Requires Ollama running locally
* Designed for evaluation-focused AI workflows

---

## 👤 Author

Manoj Prasad
MCA Graduate (2023)
AI Engineer Candidate

---
