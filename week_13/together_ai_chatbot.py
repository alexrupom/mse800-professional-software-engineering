from together import Together
client = Together(api_key="mock-api")

def instructor_chatbot():
    """Command-line AI Itinerary Chatbot."""
    print("Welcome to AI Itinerary recommender! Answer a few questions to get personalized itenary advice.\n")
    
    days = input("How many (days): ")
    location = input("Where is the destination (city name): ")
    age = input("Enter your age: ")
    budget = input("Enter your budget in NZD: ")
    activity_level = input("Enter activity level(High, Medium, Low): ")

    # Construct prompt
    content = f"""
    Please generate a travel itinerary using the following information:
      {{
          "days": {days},
          "location": "{location}",
          "age": {age},
          "activity_level": {activity_level},
          "budget": "{budget} NZD",
      }}
    """
    
    try:
        completion = client.chat.completions.create(
            model="meta-llama/Meta-Llama-3.1-8B-Instruct-Turbo",
            messages=[
                {"role": "user", "content": content}
            ],
        )
        
        print("\n My Name is Hadi as AI Itinerary expert:")
        print(completion.choices[0].message.content)
        
    except Exception as e:
        print("Error communicating with OpenAI API:", e)

if __name__ == "__main__":
    instructor_chatbot()
