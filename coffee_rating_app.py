# Coffee Rating Application
 
def get_rating():
    print("=== Coffee Rating Application ===")
 
    coffee_name = input("Enter Coffee Name: ")
    aroma = int(input("Rate Aroma (1-5): "))
    taste = int(input("Rate Taste (1-5): "))
    texture = int(input("Rate Texture (1-5): "))
    presentation = int(input("Rate Presentation (1-5): "))
 
    average_rating = (aroma + taste + texture + presentation) / 4
 
    if average_rating >= 4.5:
        review = "Excellent Coffee ☕"
    elif average_rating >= 3.5:
        review = "Good Coffee 👍"
    elif average_rating >= 2.5:
        review = "Average Coffee 🙂"
    else:
        review = "Needs Improvement 👎"
 
    print("\n===== Rating Report =====")
    print(f"Coffee Name: {coffee_name}")
    print(f"Average Rating: {average_rating:.2f}/5")
    print(f"Review: {review}")
 
get_rating()
