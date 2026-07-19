from dotenv import load_dotenv
load_dotenv()

from graph import app

def main():
    print("--- 🎓 Welcome to the UniGuide-Agent ---")
    
    print("\nPlease select your programme:")
    print("1. BCA")
    print("2. BBA")
    print("3. B.Com (H)")
    
    choice = input("\nEnter 1, 2, or 3: ")
    programme_map = {
        "1": "BCA",
        "2": "BBA",
        "3": "B.Com (H)"
    }
    student_programme = programme_map.get(choice, "BCA")
    print(f"\nGreat! You're set as a {student_programme} student.")

    print("\nHow can I help you today? (Type 'exit' to quit)")
    
    while True:
        user_query = input("\nYou: ")
        
        if user_query.lower() in ["exit", "quit"]:
            print("Assistant: Goodbye! Have a great day.")
            break
        
        result = app.invoke({
            "programme": student_programme,
            "messages": [("human", user_query)],
            "query_type": "",
            "retrieved_context": ""
        })
        
        print(f"Assistant: {result['messages'][-1].content}")

if __name__ == "__main__":
    main()