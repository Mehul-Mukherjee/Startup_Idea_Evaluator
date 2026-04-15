# 🚀 Startup Idea Evaluator

A **VC-style decision engine** that evaluates startup ideas using a weighted scoring system.
This project simulates how investors analyze startups based on key business factors and provides a **Go / No-Go recommendation**.

---

## 📌 Overview

The **Startup Idea Evaluator** allows users to input a startup idea and score it across critical dimensions such as:

* Market Size
* Competition
* Scalability
* Revenue Potential
* Execution Complexity

Each factor is weighted, normalized, and combined into a final **investment score**, followed by a decision recommendation.

---

## 🧠 Key Features

* 📊 **Weighted Decision Matrix** (Investor-style scoring)
* ⚖️ **Customizable Weights** for each factor
* 🔄 **Normalization Layer** (consistent scoring)
* 🚦 **Go / No-Go Decision Engine**
* 🖥️ **Interactive UI (Streamlit)**
* 🧩 Modular architecture (easy to extend)

---

## 🏗️ Project Structure

```
Startup_Idea_Evaluator/
│
├── app/
│   └── ui.py                # Streamlit UI
│
├── core/
│   ├── evaluator.py        # Weighted scoring logic
│   ├── decision.py         # Investment decision engine
│
├── utils/
│   └── normalization.py    # Data normalization
│
├── data/
│   └── sample.json         # Sample inputs (optional)
│
├── requirements.txt
└── README.md
```

---

## ⚙️ How It Works

1. User inputs startup parameters (0–10 scale)
2. Values are normalized to a 0–1 range
3. Weighted scoring is applied:

```
Score = Σ (weight × factor)
```

4. Final decision is generated:

* 🚀 **Strong Invest (Go)** → Score ≥ 0.75
* ⚖️ **Moderate (Consider)** → 0.5 ≤ Score < 0.75
* ❌ **No-Go** → Score < 0.5

---

## ▶️ Installation & Setup

### 1. Clone the repository

```bash
git clone git@github.com:Mehul-Mukherjee/Startup_Idea_Evaluator.git
cd Startup_Idea_Evaluator
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the app

```bash
streamlit run app/ui.py
```

---

## 🧪 Example Use Case

Evaluate a startup like:

**AI Resume Builder**

* Market: 9
* Competition: 6
* Scalability: 9
* Revenue: 8
* Execution: 5

👉 Output:

* High score
* 🚀 Strong Invest (Go)

---

## 🔮 Future Improvements

* 📊 Multi-startup comparison dashboard
* 📈 Visualization (charts & rankings)
* 🧠 AI-generated explanations (LLM integration)
* 🌐 Deploy as a live web app
* 💾 Save and compare historical evaluations

---

## 💼 Why This Project Matters

This project demonstrates:

* Product thinking
* Decision system design
* Data modeling
* Practical AI/logic integration
* Clean modular architecture

---

## 📜 License

This project is open-source and available under the MIT License.

---

## 👤 Author

**Mehul Mukherjee**
AI & Software Engineering Student

---

⭐ If you found this useful, consider giving it a star!
