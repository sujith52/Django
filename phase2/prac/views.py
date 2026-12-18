from django.shortcuts import render
from datetime import date

# Create your views here.

def home(req):
    return render(req, 'base.html')

def dash(req):
    context = { 
        "user" : {"name": "sujith kumar", "role": "full stack developer"},
        "published_on" : date(2019, 9, 19),
        "bio" : "",
        "summary" : "Django is a beautiful language without hard complexity.",
        "posts" : [
            {"title": "A RSA encription cracking !", "published": True},
            {"title": "A Skydive malware agent !", "published": False},
            {"title": "removing saftey parameter for a open source model.", "published": True},
        ]
    }
    return render(req, 'prac/dashboard.html', context)

def nav(req):
    return render(req, 'prac/nav.html')

def footer(req):
    return render(req, 'prac/footer.html')

def novels(req):
    novels = [
        "emperor domination", "martial god asura", "martial peak", "soul land", "journey of mortal to immortality"
    ]
    context = {
        "novels": novels
    }
    return render(req, 'prac/novels.html', context)

def port(req):
    return render(req, 'prac/portfolio.html')

def cook(req):
    RECIPES = [
    {
        "slug": "garlic-butter-paneer-bowl",
        "title": "Garlic Butter Paneer Bowl",
        "category": "Dinner",
        "prep_time": "10 mins",
        "cook_time": "15 mins",
        "servings": 2,
        "summary": "Pan-seared paneer cubes tossed in garlicky herb butter over steamed rice.",
        "ingredients": [
            "200g paneer, cubed",
            "2 tbsp butter",
            "4 cloves garlic, minced",
            "1 cup cooked basmati rice",
            "1/2 tsp chili flakes",
            "Fresh coriander, chopped",
        ],
        "steps": [
            "Melt butter in a skillet over medium heat and saute garlic for 30 seconds.",
            "Add paneer cubes and sear until golden on all sides.",
            "Season with chili flakes and salt, then serve over warm rice with coriander.",
        ],
    },
    {
        "slug": "overnight-berry-oats",
        "title": "Overnight Berry Oats",
        "category": "Breakfast",
        "prep_time": "5 mins",
        "cook_time": "0 mins",
        "servings": 1,
        "summary": "No-cook make-ahead oats soaked in milk and topped with berries and chia.",
        "ingredients": [
            "1/2 cup rolled oats",
            "1/2 cup milk (or oat milk)",
            "1 tbsp chia seeds",
            "1 tsp honey or maple syrup",
            "1/3 cup mixed berries",
        ],
        "steps": [
            "Combine oats, milk, chia seeds, and honey in a jar and stir well.",
            "Cover and chill in the fridge for at least 4 hours or overnight.",
            "Top with berries before serving.",
        ],
    },
    {
        "slug": "lemon-herb-chickpea-salad",
        "title": "Lemon Herb Chickpea Salad",
        "category": "Lunch",
        "prep_time": "12 mins",
        "cook_time": "0 mins",
        "servings": 2,
        "summary": "Crisp cucumber, cherry tomatoes, and chickpeas in a bright lemon vinaigrette.",
        "ingredients": [
            "1 can (400g) chickpeas, rinsed and drained",
            "1/2 cucumber, diced",
            "1 cup cherry tomatoes, halved",
            "2 tbsp olive oil",
            "Juice of 1 lemon",
            "Salt and black pepper to taste",
        ],
        "steps": [
            "Toss chickpeas, cucumber, and tomatoes in a mixing bowl.",
            "Whisk olive oil, lemon juice, salt, and pepper into a dressing.",
            "Pour dressing over the salad and mix evenly.",
        ],
    },
    {
        "slug": "masala-chai-mug-cake",
        "title": "Masala Chai Mug Cake",
        "category": "Dessert",
        "prep_time": "3 mins",
        "cook_time": "2 mins",
        "servings": 1,
        "summary": "Warm single-serve spiced cake baked in a microwave mug.",
        "ingredients": [
            "4 tbsp all-purpose flour",
            "2 tbsp sugar",
            "1/4 tsp baking powder",
            "1/4 tsp cardamom-cinammon spice blend",
            "3 tbsp milk",
            "1 tbsp melted butter",
        ],
        "steps": [
            "Whisk dry ingredients directly inside a microwave-safe mug.",
            "Stir in milk and melted butter until smooth.",
            "Microwave for 90-120 seconds until set, then cool slightly.",
        ],
    },
    ]
    context = {"recipies": RECIPES}
    return render(req, 'prac/cook.html', context)