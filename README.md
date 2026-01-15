
# 🕵️‍♂️ Aadhaar Demographic Forensic Analysis (Hackathon 2026)

> **Status:** 🏆 Project Complete | **Focus:** Forensic Data Audit & Policy Intelligence  
> **Tech Stack:** Python (Pandas, Matplotlib), Javascript (Chart.js)

## 📜 Project Overview
This project goes beyond simple data visualization to perform a **Forensic Audit** of Aadhaar demographic update data (March 2025 - Dec 2025). 

Instead of taking the raw government dataset at face value, we applied rigorous data cleaning and statistical anomaly detection to uncover **hidden operational inefficiencies, data leakage (duplicates), and potential fraud farms.**

## 🚨 Key Forensic Findings

By cleaning **473,601 Duplicate Rows (23% of dataset)**, we revealed a completely different reality than what the raw data suggested:

1.  **The "Ghost Data" Crisis**: 23% of reported national volume was junk data (duplicates), inflating performance metrics.
2.  **The "Delhi Paradox"**: While UP has volume, **Delhi** is the efficiency king (120 updates/center/day vs UP's 48).
3.  **"Unkillable" Fraud Farms**: We identified specific pincodes (e.g., `273213`, `1159562`) processing **16,000+ updates/day**—a statistical impossibility suggesting automated bots/fraud.
4.  **The Child Enrollment Gap**: True child update compliance (Age 5-17) is only **9.8%**, far below the target.

## 🛠️ Repository Structure

| File | Description |
| :--- | :--- |
| **`clean_analysis.py`** | 🧠 **The Core Forensic Engine.** Removes duplicates, fixes state typos, and recalculates "True" metrics. |
| **`detailed_analysis.py`** | 📊 Initial EDA script (Raw Data Analysis) for baseline comparison. |
| **`generate_dashboard.py`** | 🌐 Generates the interactive `aadhaar_dashboard.html`. |
| **`Aadhaar_Government_Action_Plan.md`** | 🏛️ **Strategic Policy Document** outlining 5 actionable governance changes. |
| **`forensic_graphs/`** | 📉 Evidence charts: Efficiency Paradox, Ghost Data Pie Chart, Fraud Scatter Plots. |

## 🚀 How to Run

1.  **Install Dependencies:**
    ```bash
    pip install pandas matplotlib
    ```
2.  **Run the Forensic Audit:**
    ```bash
    python clean_analysis.py
    ```
3.  **View the Dashboard:**
    Open `aadhaar_dashboard.html` in your browser.

## 📊 Visual Evidence

### 1. The "Delhi Paradox" (Efficiency vs Volume)
![Efficiency Chart](forensic_graphs/forensic_2_efficiency.png)

### 2. Fraud Farm Detection (Scatter Plot)
![Fraud Scatter](forensic_graphs/forensic_3_fraud.png)

---
*Created for UIDAI Hackathon 2026*
