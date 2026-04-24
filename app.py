import streamlit as st
import pandas as pd
from data import COMMON_FOODS, RESTAURANT_MENUS
st.set_page_config(
    page_title="AI Nutrition Companion",
    page_icon="🥗",
    layout="wide"
)


def calculate_bmr(sex, weight_kg, height_cm, age):
    if sex == "Male":
        return 10 * weight_kg + 6.25 * height_cm - 5 * age + 5
    return 10 * weight_kg + 6.25 * height_cm - 5 * age - 161

def activity_multiplier(activity):
    return {
        "Sedentary": 1.2,
        "Lightly active": 1.375,
        "Moderately active": 1.55,
        "Very active": 1.725
    }[activity]

def estimate_targets(sex, age, weight_kg, height_cm, activity, goal):
    calories = calculate_bmr(sex, weight_kg, height_cm, age) * activity_multiplier(activity)

    if goal == "Weight loss":
        calories -= 400
    elif goal == "Weight gain":
        calories += 300

    return {
        "calories": round(calories),
        "protein": round(weight_kg * 1.2),
        "fiber": 34 if sex == "Male" else 28,
        "sodium": 2300,
        "sugar": 50
    }

def sum_foods(selected_foods):
    total = {"calories": 0, "protein": 0, "carbs": 0, "fat": 0, "fiber": 0, "sodium": 0, "sugar": 0}
    for food in selected_foods:
        for key in total:
            total[key] += COMMON_FOODS[food][key]
    return total

def classify_item(item, meal_target):
    score = 100

    if item["calories"] > meal_target * 1.25:
        score -= 30
    elif item["calories"] > meal_target:
        score -= 15

    if item["sodium"] > 1200:
        score -= 25
    elif item["sodium"] > 900:
        score -= 15

    if item["sugar"] > 20:
        score -= 10

    if item["protein"] >= 25:
        score += 10
    elif item["protein"] < 10:
        score -= 10

    if item["fiber"] >= 5:
        score += 10
    elif item["fiber"] < 3:
        score -= 5

    if score >= 85:
        label = "Light / Best Fit"
    elif score >= 65:
        label = "Medium / Acceptable"
    else:
        label = "Heavy / Limit or Modify"

    return score, label

def explain_item(item, label):
    reasons = []

    if item["calories"] >= 800:
        reasons.append("high calories")
    if item["sodium"] >= 1000:
        reasons.append("high sodium")
    if item["protein"] >= 25:
        reasons.append("good protein")
    if item["fiber"] >= 5:
        reasons.append("good fiber")
    if item["sugar"] >= 20:
        reasons.append("higher sugar")

    if not reasons:
        reasons.append("it fits reasonably with your current daily target")

    return f"This is classified as **{label}** because it has " + ", ".join(reasons) + "."

st.title("🥗 AI-First Nutrition Companion")
st.write("A web-based nutrition assistant that recommends restaurant meals based on your profile, meals already eaten, time of day, and daily nutrition goals.")

st.warning("Educational prototype only. This is not medical advice. Consult a registered dietitian or physician for medical conditions.")

st.sidebar.header("User Profile")

sex = st.sidebar.selectbox("Sex", ["Male", "Female"])
age = st.sidebar.number_input("Age", min_value=10, max_value=100, value=25)
height_cm = st.sidebar.number_input("Height in cm", min_value=100, max_value=230, value=175)
weight_kg = st.sidebar.number_input("Weight in kg", min_value=30, max_value=200, value=70)

activity = st.sidebar.selectbox("Activity Level", ["Sedentary", "Lightly active", "Moderately active", "Very active"])
goal = st.sidebar.selectbox("Goal", ["Maintain weight", "Weight loss", "Weight gain"])
diet_preference = st.sidebar.selectbox("Diet Preference", ["No restriction", "Low sodium", "High protein"])

targets = estimate_targets(sex, age, weight_kg, height_cm, activity, goal)

st.sidebar.subheader("Estimated Daily Targets")
st.sidebar.write(f"Calories: **{targets['calories']} kcal**")
st.sidebar.write(f"Protein: **{targets['protein']} g**")
st.sidebar.write(f"Fiber: **{targets['fiber']} g**")
st.sidebar.write(f"Sodium limit: **{targets['sodium']} mg**")

col1, col2 = st.columns(2)

with col1:
    st.header("1. What did you eat today?")
    selected_breakfast = st.multiselect(
        "Select breakfast items",
        list(COMMON_FOODS.keys()),
        default=["Overnight oats", "Banana"]
    )
    breakfast_total = sum_foods(selected_breakfast)
    st.subheader("Breakfast Summary")
    st.dataframe(pd.DataFrame([breakfast_total]), use_container_width=True)

with col2:
    st.header("2. Restaurant Situation")
    restaurant = st.selectbox("Select restaurant", list(RESTAURANT_MENUS.keys()))
    meal_time = st.selectbox("Meal time", ["Breakfast", "Lunch", "Dinner", "Snack"], index=1)

    st.info(
        f"Notification: You are planning to eat at **{restaurant}** for **{meal_time}**. "
        "The system will suggest healthier choices based on what you already ate today."
    )

remaining_calories = targets["calories"] - breakfast_total["calories"]
remaining_protein = targets["protein"] - breakfast_total["protein"]
remaining_fiber = targets["fiber"] - breakfast_total["fiber"]
remaining_sodium = targets["sodium"] - breakfast_total["sodium"]

if meal_time == "Breakfast":
    meal_target = targets["calories"] * 0.25
elif meal_time == "Lunch":
    meal_target = targets["calories"] * 0.35
elif meal_time == "Dinner":
    meal_target = targets["calories"] * 0.30
else:
    meal_target = targets["calories"] * 0.10

st.header("3. Remaining Daily Nutrition Context")

m1, m2, m3, m4 = st.columns(4)
m1.metric("Remaining Calories", f"{round(remaining_calories)} kcal")
m2.metric("Remaining Protein", f"{round(remaining_protein)} g")
m3.metric("Remaining Fiber", f"{round(remaining_fiber)} g")
m4.metric("Remaining Sodium", f"{round(remaining_sodium)} mg")

st.write(f"For this **{meal_time.lower()}**, your approximate calorie target is **{round(meal_target)} kcal**.")

st.header("4. Restaurant Menu Recommendations")

results = []

for item in RESTAURANT_MENUS[restaurant]:
    score, label = classify_item(item, meal_target)

    if diet_preference == "Low sodium" and item["sodium"] > 900:
        score -= 15
        label = "Heavy / Limit or Modify"

    if diet_preference == "High protein" and item["protein"] >= 25:
        score += 5

    results.append({
        "Item": item["item"],
        "Category": item["category"],
        "Calories": item["calories"],
        "Protein": item["protein"],
        "Fiber": item["fiber"],
        "Sodium": item["sodium"],
        "Sugar": item["sugar"],
        "Score": score,
        "Classification": label,
        "Reason": explain_item(item, label)
    })

df = pd.DataFrame(results).sort_values(by="Score", ascending=False)

st.dataframe(
    df[["Item", "Category", "Calories", "Protein", "Fiber", "Sodium", "Sugar", "Score", "Classification"]],
    use_container_width=True
)

top = df.iloc[0]

st.subheader("Top Recommendation")
st.success(f"Best option: **{top['Item']}** — {top['Classification']}")
st.write(top["Reason"])

st.subheader("Personalized AI-Style Guidance")

if breakfast_total["carbs"] > 50:
    breakfast_note = "Your breakfast was carb-rich because of oats and banana. For lunch, prioritize protein, vegetables, and fiber."
else:
    breakfast_note = "Your breakfast was moderate, so your next meal can focus on balanced calories, protein, and fiber."

st.write(
    f"""
Based on your profile and today's meals, your best option at **{restaurant}** is **{top['Item']}**.

{breakfast_note}

Try to avoid very heavy combinations like creamy pasta plus dessert or a full sandwich plus pastry, because they may increase calories, sodium, and refined carbohydrates for the day.
"""
)

st.subheader("Detailed Item Explanations")

for _, row in df.iterrows():
    with st.expander(f"{row['Item']} — {row['Classification']}"):
        st.write(row["Reason"])
        st.write(f"Calories: {row['Calories']} kcal")
        st.write(f"Protein: {row['Protein']} g")
        st.write(f"Fiber: {row['Fiber']} g")
        st.write(f"Sodium: {row['Sodium']} mg")

        if row["Classification"] == "Heavy / Limit or Modify":
            st.warning("Suggestion: Choose a smaller portion, share it, skip dessert, or balance with a lighter dinner.")
        elif row["Classification"] == "Medium / Acceptable":
            st.info("Suggestion: This can fit your day, but avoid sugary drinks or extra sides.")
        else:
            st.success("Suggestion: This is one of the better choices for your current daily balance.")

st.header("Future Upgrades")
st.markdown(
    """
- Connect to USDA FoodData Central.
- Add real restaurant menu APIs or uploaded menu PDFs.
- Add user login and meal history.
- Add push notifications.
- Add barcode scanning.
- Convert this web app into a mobile-ready PWA.
"""
)
