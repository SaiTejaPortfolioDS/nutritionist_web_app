# AI Nutrition Companion

![Python](https://img.shields.io/badge/Python-3.10-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B?logo=streamlit&logoColor=white)
![Domain](https://img.shields.io/badge/Domain-Population%20Health-4CAF50)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)

## Overview

A **Streamlit-based population health web application** that helps users make informed restaurant meal choices based on their personal health profile and daily nutrition targets. The app applies clinical nutrition formulas and a rule-based classification model across **20+ population health variables** to deliver personalized dietary guidance.

> Educational prototype — not a substitute for professional medical or dietitian advice.

---

## Features

### Personal Health Profile
- Collects demographic and health inputs: sex, age, height, weight, activity level, dietary goal, and dietary preferences (low sodium, high protein, etc.)
- Computes **Basal Metabolic Rate (BMR)** using the **Mifflin-St Jeor equation** — the clinical gold standard for energy expenditure estimation
- Applies activity multipliers to derive personalized **daily calorie and macronutrient targets**

### Meal Logging & Tracking
- Users log breakfast items from a built-in food database covering common meals (including Indian and Western options)
- Tracks calories, protein, carbohydrates, fat, fiber, sodium, and sugar per item
- Calculates **remaining daily nutrient allowances** displayed as metric cards

### Restaurant Meal Recommendations
Scores and classifies menu items from **11 restaurants** against the user's remaining daily targets:

| Restaurant | Category |
|------------|----------|
| Chipotle | Fast Casual |
| Chick-fil-A | Fast Food |
| Subway | Fast Casual |
| Taco Bell | Fast Food |
| Starbucks | Café |
| Panera Bread | Fast Casual |
| CAVA | Health-Focused |
| La Madeleine | Sit-Down |
| The Cheesecake Factory | Sit-Down |
| Olive Garden | Sit-Down |
| Dallas Tex-Mex / Indian | Regional |

### Classification Model
Each menu item is scored across **calories, sodium, protein, fiber, and sugar** relative to the user's meal target and dietary preferences, then classified into:

| Label | Meaning |
|-------|---------|
| **Light / Best Fit** | Aligns well with remaining daily targets |
| **Medium / Acceptable** | Moderate fit — review macros |
| **Heavy / Limit or Modify** | Exceeds targets — modification suggested |

Expandable detail panels provide full nutritional breakdowns and modification suggestions per item.

---

## Tech Stack

| Component | Technology |
|-----------|-----------|
| Web framework | `Streamlit` |
| Data handling | `pandas`, `numpy` |
| Clinical formula | Mifflin-St Jeor BMR equation |
| Nutrition database | Custom `data.py` — 11 restaurants, 50+ food items |
| Scoring logic | Rule-based classification across 5 nutritional dimensions |

---

## Project Structure

```
nutritionist_web_app/
├── app.py          ← Streamlit application, UI, BMR engine, recommendation logic
├── data.py         ← Nutrition database: COMMON_FOODS + RESTAURANT_MENUS
└── requirements.txt
```

---

## Setup & Usage

```bash
# 1. Clone
git clone https://github.com/SaiTejaPortfolioDS/nutritionist_web_app.git
cd nutritionist_web_app

# 2. Install dependencies
pip install -r requirements.txt

# 3. Launch app
streamlit run app.py
```

The app opens in your browser at `http://localhost:8501`.

---

## Author

**Mohan Venkata Pavan Sai Teja Kattiboyina**
MS Business Analytics & AI — University of Texas at Dallas

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?logo=linkedin)](https://www.linkedin.com/in/saitejakmvp/)
[![Portfolio](https://img.shields.io/badge/Portfolio-saitejaportfolio.com-00897B)](https://saitejaportfolio.com)
