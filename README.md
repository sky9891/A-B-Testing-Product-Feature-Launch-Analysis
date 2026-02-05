# 📊 A/B Testing – Product Feature Launch Analysis

## Overview
This project analyzes the impact of a newly introduced product feature on user conversion.  
The focus is on designing a realistic A/B experiment, applying appropriate statistical tests, and making a data-driven rollout decision.

Rather than optimizing models, the emphasis is on experimental design, statistical reasoning, and business interpretation, similar to how A/B tests are evaluated in real product teams.

---

## Problem Statement
A product team introduced a new feature and wants to evaluate whether it improves user conversion compared to the existing experience.

**Core question:**  
Does the new feature lead to a meaningful improvement in conversion, and should it be rolled out more broadly?

---

## Experimental Design
Users are randomly assigned to one of two groups:
- **Control:** existing product experience  
- **Treatment:** new feature enabled  

**Primary metric:** Conversion rate

**Hypotheses:**
- **H₀:** Treatment conversion rate is less than or equal to control  
- **H₁:** Treatment conversion rate is higher than control  

A one-sided hypothesis is used since the objective is to detect improvement.

---

## Data Generation
- The dataset is synthetically generated to simulate a realistic A/B testing scenario  
- Conversion events follow a binomial process with predefined probabilities  
- A small imbalance between control and treatment sizes is introduced to reflect real production traffic patterns  

**Key assumptions:**
- Users act independently  
- Assignment is random  
- Conversion probabilities remain stable during the experiment  
- No interference between users  

---

## Statistical Analysis
- A one-sided two-sample **Z-test for proportions** is applied  
- This test is suitable for binary outcomes with sufficiently large samples  

The analysis focuses on:
- Conversion rates for each group  
- Absolute conversion lift  
- p-value as evidence against the null hypothesis  

---

## Results
The treatment group achieved a higher conversion rate than the control group, with an observed lift of approximately **2–3 percentage points**.  
The result was statistically significant (p-value < 0.05), indicating that the observed improvement is unlikely to be due to random chance alone.

---

## Business Interpretation
Although the result is statistically significant, a rollout decision should not rely on p-values alone.  
Factors such as effect size, potential novelty effects, and the cost of incorrect decisions should also be considered.

A staged rollout or longer experiment would help validate the stability of the observed lift before full deployment.

---

## How to Run the Project

```bash
pip install -r requirements.txt
python src/data_gen.py
streamlit run app.py
