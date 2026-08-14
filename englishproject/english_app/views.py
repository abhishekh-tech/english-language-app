from django.shortcuts import render

navbar = [
        {"name":"Home","url":"/"},
        {"name":"Lessons","url":"/lessons/"},
        {"name":"Quiz","url":"/quiz/"},
        {"name":"About","url":"/about/"}
    ]

sidebar = [
        {"name":"Dashboard","url":"/dashboard/"},
        {"name":"Vocabulary","url":"/vocab/"},
        {"name":"Practice","url":"/practice/"},
        {"name":"Listening","url":"/listen/"},
        {"name":"Settings","url":"/settings/"}
    ]

def home(request):
    return render(request,'english_app/index.html',{'navbar':navbar, 'sidebar':sidebar})

def lessons(request):
    lessons = [
        {"title":"Alphabets & Sounds","desc":"Learn English letters and how to pronounce them correctly."},
        {"title":"Basic Vocabulary","desc":"Understand common everyday words used in daily life."},
        {"title":"Foods & Drinks Vocabulary","desc":"Learn names of common foods and beverages."},
        {"title":"Parts of Speech","desc":"Learn nouns, verbs, adverbs, prepositions, adjectives, and more."},
        {"title":"Nouns","desc":"Learn about people, places, animals, and things."},
        {"title":"Pronouns","desc":"Learn words use instead of nouns."}
    ]
    return render(request,'english_app/lessons.html',{'lessons':lessons,'navbar':navbar, 'sidebar':sidebar})

def vocab(request):
    vocabulary = [
        {
            "word": "Happy",
            "meaning": "Feeling joy or pleasure",
            "sentence": "I feel happy today.",
            "synonym": "Joyful",
            "antonym": "Sad",
            "pronunciation": "/ˈhæpi/",
            "category": "Emotion"
        },
        {
            "word": "Run",
            "meaning": "To move quickly using your legs",
            "sentence": "She runs every morning.",
            "synonym": "Sprint",
            "antonym": "Walk",
            "pronunciation": "/rʌn/",
            "category": "Action"
        },
        {
            "word": "Apple",
            "meaning": "A sweet fruit",
            "sentence": "I eat an apple daily.",
            "synonym": "Fruit",
            "antonym": "—",
            "pronunciation": "/ˈæpəl/",
            "category": "Food"
        },
        {
            "word": "Teacher",
            "meaning": "A person who teaches students",
            "sentence": "My teacher is very kind.",
            "synonym": "Instructor",
            "antonym": "Student",
            "pronunciation": "/ˈtiːtʃər/",
            "category": "People"
        }
    ]

    return render(request, "english_app/vocab.html", {
        "vocabulary": vocabulary,
        "navbar":navbar,
        "sidebar":sidebar
    })

def dashboard(request):
    dashboard_data = {
        "user":{
            "name":"Abhishekh",
            "level":"Beginner",
            "points":120,
        },
        "stats":{
            "courses_completed":2,
            "quizzes_taken":5,
            "accuracy":80
        },
        "recent_courses":[
            {"title":"Basic Vocabulary","progress":100},
            {"title":"Daily Conversation","progress":60},
            {"title":"Grammar Basics","progress":30}
        ]
    }

    return render(request,"english_app/dashboard.html",{"data":dashboard_data,"navbar":navbar,"sidebar":sidebar})

def about(request):

    about_data = {
        "title":"About English Learning Platform",
        "description":"Our platform helps learners improve their Englsih through simple, interactive lessons.",
        "mission":"Our mission is to make English Learning simple, practical, and enjoyable.",
        "features": [
            "Vocabulary learning",
            "Grammar lessons",
            "Interactive quizzes",
            "Listening practice",
            "Speaking practice"
        ]
    }

    return render(request, "english_app/about.html", {"about":about_data})