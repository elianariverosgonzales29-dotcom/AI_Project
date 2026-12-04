def recommend_books(category):
    books = {
        "technology": [
            "Python Crash Course",
            "Artificial Intelligence",
            "Deep Learning"
        ],
        "marketing": [
            "Marketing 5.0",
            "This is Marketing",
            "Contagious"
        ],
        "business": [
            "Atomic Habits",
            "Rich Dad Poor Dad",
            "The Lean Startup"
        ]
    }

    return books.get(category.lower(), ["No recommendations found."])


category = input("Enter a category: ")
recommendations = recommend_books(category)

print("\nRecommendations:")
for book in recommendations:
    print("-", book)
