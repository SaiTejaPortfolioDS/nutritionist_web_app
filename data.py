COMMON_FOODS = {
    # Breakfast
    "Overnight oats": {"calories": 300, "protein": 10, "carbs": 50, "fat": 7, "fiber": 8, "sodium": 120, "sugar": 10},
    "Banana": {"calories": 105, "protein": 1, "carbs": 27, "fat": 0, "fiber": 3, "sodium": 1, "sugar": 14},
    "Apple": {"calories": 95, "protein": 0, "carbs": 25, "fat": 0, "fiber": 4, "sodium": 2, "sugar": 19},
    "Greek yogurt": {"calories": 150, "protein": 15, "carbs": 12, "fat": 4, "fiber": 0, "sodium": 70, "sugar": 8},
    "Eggs": {"calories": 140, "protein": 12, "carbs": 1, "fat": 10, "fiber": 0, "sodium": 140, "sugar": 0},
    "Avocado toast": {"calories": 320, "protein": 8, "carbs": 35, "fat": 17, "fiber": 8, "sodium": 430, "sugar": 4},
    "Idli with sambar": {"calories": 300, "protein": 10, "carbs": 52, "fat": 5, "fiber": 6, "sodium": 700, "sugar": 5},
    "Dosa with chutney": {"calories": 420, "protein": 9, "carbs": 60, "fat": 15, "fiber": 4, "sodium": 850, "sugar": 4},
    "Upma": {"calories": 350, "protein": 8, "carbs": 55, "fat": 10, "fiber": 5, "sodium": 650, "sugar": 4},
    "Poha": {"calories": 330, "protein": 7, "carbs": 58, "fat": 8, "fiber": 4, "sodium": 600, "sugar": 5},
    "Coffee with milk": {"calories": 80, "protein": 4, "carbs": 8, "fat": 3, "fiber": 0, "sodium": 50, "sugar": 6},

    # Lunch/Dinner common foods
    "White rice": {"calories": 205, "protein": 4, "carbs": 45, "fat": 0, "fiber": 1, "sodium": 2, "sugar": 0},
    "Brown rice": {"calories": 215, "protein": 5, "carbs": 45, "fat": 2, "fiber": 4, "sodium": 10, "sugar": 1},
    "Chapati": {"calories": 120, "protein": 4, "carbs": 20, "fat": 3, "fiber": 3, "sodium": 150, "sugar": 1},
    "Dal": {"calories": 220, "protein": 13, "carbs": 35, "fat": 4, "fiber": 10, "sodium": 600, "sugar": 3},
    "Paneer curry": {"calories": 450, "protein": 20, "carbs": 18, "fat": 34, "fiber": 3, "sodium": 850, "sugar": 6},
    "Chicken curry": {"calories": 380, "protein": 32, "carbs": 12, "fat": 22, "fiber": 3, "sodium": 850, "sugar": 5},
    "Grilled chicken": {"calories": 280, "protein": 42, "carbs": 2, "fat": 10, "fiber": 0, "sodium": 550, "sugar": 1},
    "Salad with dressing": {"calories": 350, "protein": 12, "carbs": 28, "fat": 22, "fiber": 7, "sodium": 750, "sugar": 8},
    "Protein smoothie": {"calories": 300, "protein": 25, "carbs": 35, "fat": 7, "fiber": 5, "sodium": 180, "sugar": 22},
    "Pizza slice": {"calories": 285, "protein": 12, "carbs": 36, "fat": 10, "fiber": 2, "sodium": 640, "sugar": 4},
    "Burger": {"calories": 650, "protein": 30, "carbs": 50, "fat": 35, "fiber": 3, "sodium": 1100, "sugar": 8},
    "French fries": {"calories": 365, "protein": 4, "carbs": 48, "fat": 17, "fiber": 4, "sodium": 300, "sugar": 0},
}

RESTAURANT_MENUS = {
    "La Madeleine": [
        {"item": "Tomato Basil Soup + Side Salad", "category": "Soup/Salad", "calories": 420, "protein": 12, "carbs": 42, "fat": 22, "fiber": 6, "sodium": 780, "sugar": 8},
        {"item": "Chicken Caesar Salad", "category": "Salad", "calories": 560, "protein": 35, "carbs": 18, "fat": 38, "fiber": 5, "sodium": 950, "sugar": 4},
        {"item": "Turkey Bistro Sandwich", "category": "Sandwich", "calories": 650, "protein": 32, "carbs": 55, "fat": 30, "fiber": 4, "sodium": 1250, "sugar": 7},
        {"item": "Creamy Pasta", "category": "Pasta", "calories": 920, "protein": 28, "carbs": 95, "fat": 45, "fiber": 4, "sodium": 1450, "sugar": 9},
        {"item": "Fruit Cup", "category": "Side", "calories": 120, "protein": 1, "carbs": 30, "fat": 0, "fiber": 4, "sodium": 5, "sugar": 22},
    ],

    "The Cheesecake Factory": [
        {"item": "SkinnyLicious Chicken Pasta", "category": "Pasta", "calories": 590, "protein": 35, "carbs": 55, "fat": 22, "fiber": 6, "sodium": 1050, "sugar": 8},
        {"item": "Grilled Salmon", "category": "Seafood", "calories": 720, "protein": 45, "carbs": 38, "fat": 42, "fiber": 5, "sodium": 980, "sugar": 6},
        {"item": "Chicken Madeira", "category": "Entrée", "calories": 1250, "protein": 70, "carbs": 85, "fat": 65, "fiber": 6, "sodium": 2100, "sugar": 12},
        {"item": "Factory Burger", "category": "Burger", "calories": 1300, "protein": 48, "carbs": 75, "fat": 82, "fiber": 5, "sodium": 2450, "sugar": 14},
        {"item": "Original Cheesecake Slice", "category": "Dessert", "calories": 830, "protein": 12, "carbs": 63, "fat": 59, "fiber": 1, "sodium": 510, "sugar": 51},
    ],

    "Chipotle": [
        {"item": "Chicken Bowl with Brown Rice and Fajita Veggies", "category": "Bowl", "calories": 640, "protein": 45, "carbs": 70, "fat": 22, "fiber": 12, "sodium": 1250, "sugar": 6},
        {"item": "Steak Salad Bowl", "category": "Salad Bowl", "calories": 520, "protein": 40, "carbs": 38, "fat": 25, "fiber": 10, "sodium": 1100, "sugar": 5},
        {"item": "Veggie Bowl with Guacamole", "category": "Vegetarian Bowl", "calories": 720, "protein": 18, "carbs": 88, "fat": 32, "fiber": 18, "sodium": 1350, "sugar": 7},
        {"item": "Chicken Burrito", "category": "Burrito", "calories": 950, "protein": 50, "carbs": 105, "fat": 35, "fiber": 13, "sodium": 1850, "sugar": 8},
        {"item": "Chips and Queso", "category": "Side", "calories": 780, "protein": 18, "carbs": 82, "fat": 42, "fiber": 7, "sodium": 1280, "sugar": 5},
    ],

    "CAVA": [
        {"item": "Greens + Grains Bowl with Chicken", "category": "Mediterranean Bowl", "calories": 650, "protein": 38, "carbs": 62, "fat": 28, "fiber": 10, "sodium": 1150, "sugar": 8},
        {"item": "Harissa Avocado Bowl", "category": "Bowl", "calories": 850, "protein": 34, "carbs": 76, "fat": 45, "fiber": 13, "sodium": 1450, "sugar": 9},
        {"item": "Greek Salad Bowl", "category": "Salad", "calories": 520, "protein": 25, "carbs": 32, "fat": 32, "fiber": 8, "sodium": 980, "sugar": 7},
        {"item": "Falafel Pita", "category": "Pita", "calories": 780, "protein": 22, "carbs": 92, "fat": 34, "fiber": 12, "sodium": 1500, "sugar": 8},
        {"item": "Lentil Avocado Bowl", "category": "Vegetarian Bowl", "calories": 700, "protein": 24, "carbs": 80, "fat": 30, "fiber": 18, "sodium": 1250, "sugar": 9},
    ],

    "Panera Bread": [
        {"item": "Half Turkey Sandwich + Salad", "category": "You Pick Two", "calories": 520, "protein": 28, "carbs": 58, "fat": 20, "fiber": 7, "sodium": 1250, "sugar": 8},
        {"item": "Chicken Noodle Soup + Apple", "category": "Soup/Side", "calories": 330, "protein": 19, "carbs": 48, "fat": 7, "fiber": 6, "sodium": 980, "sugar": 18},
        {"item": "Mediterranean Veggie Sandwich", "category": "Sandwich", "calories": 640, "protein": 24, "carbs": 106, "fat": 14, "fiber": 8, "sodium": 1350, "sugar": 12},
        {"item": "Mac and Cheese Bowl", "category": "Entrée", "calories": 950, "protein": 35, "carbs": 70, "fat": 60, "fiber": 3, "sodium": 2100, "sugar": 12},
        {"item": "Green Goddess Cobb Salad with Chicken", "category": "Salad", "calories": 530, "protein": 42, "carbs": 25, "fat": 30, "fiber": 7, "sodium": 1050, "sugar": 6},
    ],

    "Chick-fil-A": [
        {"item": "Grilled Chicken Sandwich", "category": "Sandwich", "calories": 390, "protein": 28, "carbs": 44, "fat": 12, "fiber": 3, "sodium": 770, "sugar": 9},
        {"item": "Market Salad with Grilled Chicken", "category": "Salad", "calories": 550, "protein": 28, "carbs": 42, "fat": 31, "fiber": 6, "sodium": 1020, "sugar": 18},
        {"item": "Nuggets 8-count", "category": "Chicken", "calories": 250, "protein": 27, "carbs": 11, "fat": 11, "fiber": 1, "sodium": 1210, "sugar": 1},
        {"item": "Spicy Chicken Sandwich + Fries", "category": "Combo", "calories": 910, "protein": 34, "carbs": 92, "fat": 44, "fiber": 8, "sodium": 1900, "sugar": 8},
        {"item": "Waffle Fries Medium", "category": "Side", "calories": 420, "protein": 5, "carbs": 45, "fat": 24, "fiber": 5, "sodium": 240, "sugar": 1},
    ],

    "Subway": [
        {"item": "6-inch Turkey Sandwich", "category": "Sandwich", "calories": 330, "protein": 22, "carbs": 46, "fat": 6, "fiber": 5, "sodium": 820, "sugar": 7},
        {"item": "6-inch Veggie Delite", "category": "Vegetarian Sandwich", "calories": 230, "protein": 9, "carbs": 44, "fat": 3, "fiber": 5, "sodium": 370, "sugar": 6},
        {"item": "6-inch Tuna Sandwich", "category": "Sandwich", "calories": 520, "protein": 24, "carbs": 44, "fat": 28, "fiber": 5, "sodium": 720, "sugar": 6},
        {"item": "Footlong Italian B.M.T.", "category": "Sandwich", "calories": 900, "protein": 40, "carbs": 90, "fat": 42, "fiber": 8, "sodium": 2500, "sugar": 12},
        {"item": "Protein Bowl with Chicken", "category": "Bowl", "calories": 380, "protein": 35, "carbs": 18, "fat": 18, "fiber": 6, "sodium": 900, "sugar": 6},
    ],

    "Taco Bell": [
        {"item": "Power Menu Bowl Chicken", "category": "Bowl", "calories": 470, "protein": 26, "carbs": 50, "fat": 19, "fiber": 8, "sodium": 1200, "sugar": 3},
        {"item": "Bean Burrito", "category": "Burrito", "calories": 360, "protein": 13, "carbs": 54, "fat": 10, "fiber": 9, "sodium": 1000, "sugar": 3},
        {"item": "Crunchwrap Supreme", "category": "Wrap", "calories": 540, "protein": 16, "carbs": 71, "fat": 21, "fiber": 6, "sodium": 1210, "sugar": 6},
        {"item": "Chicken Quesadilla", "category": "Quesadilla", "calories": 520, "protein": 27, "carbs": 38, "fat": 26, "fiber": 3, "sodium": 1250, "sugar": 3},
        {"item": "Nachos BellGrande", "category": "Nachos", "calories": 740, "protein": 18, "carbs": 82, "fat": 38, "fiber": 12, "sodium": 1300, "sugar": 5},
    ],

    "Olive Garden": [
        {"item": "Herb-Grilled Salmon", "category": "Seafood", "calories": 610, "protein": 45, "carbs": 45, "fat": 30, "fiber": 5, "sodium": 1150, "sugar": 5},
        {"item": "Minestrone Soup + Salad", "category": "Soup/Salad", "calories": 420, "protein": 12, "carbs": 55, "fat": 16, "fiber": 8, "sodium": 1350, "sugar": 8},
        {"item": "Chicken Alfredo", "category": "Pasta", "calories": 1570, "protein": 75, "carbs": 96, "fat": 95, "fiber": 5, "sodium": 2300, "sugar": 6},
        {"item": "Spaghetti with Marinara", "category": "Pasta", "calories": 620, "protein": 18, "carbs": 105, "fat": 14, "fiber": 8, "sodium": 1200, "sugar": 14},
        {"item": "Lasagna Classico", "category": "Pasta", "calories": 940, "protein": 50, "carbs": 65, "fat": 52, "fiber": 6, "sodium": 2100, "sugar": 12},
    ],

    "Starbucks": [
        {"item": "Spinach, Feta & Egg White Wrap", "category": "Breakfast", "calories": 290, "protein": 20, "carbs": 34, "fat": 8, "fiber": 3, "sodium": 840, "sugar": 5},
        {"item": "Turkey Bacon Egg White Sandwich", "category": "Breakfast", "calories": 230, "protein": 17, "carbs": 28, "fat": 5, "fiber": 3, "sodium": 550, "sugar": 2},
        {"item": "Protein Box with Eggs and Cheese", "category": "Snack/Meal", "calories": 470, "protein": 23, "carbs": 40, "fat": 25, "fiber": 5, "sodium": 620, "sugar": 21},
        {"item": "Blueberry Muffin", "category": "Bakery", "calories": 330, "protein": 6, "carbs": 51, "fat": 12, "fiber": 1, "sodium": 300, "sugar": 29},
        {"item": "Caramel Frappuccino Grande", "category": "Drink", "calories": 380, "protein": 4, "carbs": 55, "fat": 16, "fiber": 0, "sodium": 230, "sugar": 54},
    ],

    "Dallas Local / Tex-Mex Style": [
        {"item": "Grilled Chicken Tacos", "category": "Tacos", "calories": 520, "protein": 34, "carbs": 55, "fat": 18, "fiber": 7, "sodium": 980, "sugar": 5},
        {"item": "Veggie Tacos with Beans", "category": "Vegetarian Tacos", "calories": 480, "protein": 18, "carbs": 68, "fat": 15, "fiber": 13, "sodium": 950, "sugar": 6},
        {"item": "Chicken Fajita Plate", "category": "Fajita Plate", "calories": 780, "protein": 45, "carbs": 72, "fat": 32, "fiber": 9, "sodium": 1550, "sugar": 8},
        {"item": "Cheese Enchilada Plate", "category": "Entrée", "calories": 950, "protein": 28, "carbs": 80, "fat": 55, "fiber": 8, "sodium": 2100, "sugar": 7},
        {"item": "Chips, Salsa, and Queso", "category": "Appetizer", "calories": 850, "protein": 18, "carbs": 95, "fat": 45, "fiber": 8, "sodium": 1600, "sugar": 5},
    ],

    "Indian Restaurant Style": [
        {"item": "Tandoori Chicken + Salad", "category": "Tandoori", "calories": 520, "protein": 48, "carbs": 18, "fat": 28, "fiber": 4, "sodium": 1100, "sugar": 6},
        {"item": "Dal Tadka + Rice", "category": "Vegetarian Meal", "calories": 650, "protein": 22, "carbs": 95, "fat": 18, "fiber": 14, "sodium": 1350, "sugar": 6},
        {"item": "Chana Masala + Roti", "category": "Vegetarian Meal", "calories": 620, "protein": 24, "carbs": 85, "fat": 18, "fiber": 16, "sodium": 1200, "sugar": 8},
        {"item": "Chicken Biryani", "category": "Rice Entrée", "calories": 900, "protein": 38, "carbs": 105, "fat": 35, "fiber": 5, "sodium": 1600, "sugar": 5},
        {"item": "Paneer Butter Masala + Naan", "category": "Vegetarian Entrée", "calories": 1050, "protein": 32, "carbs": 90, "fat": 62, "fiber": 5, "sodium": 1850, "sugar": 12},
    ]
}
