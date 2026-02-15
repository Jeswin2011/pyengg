from groq import generate_response


def prompt_engg_activity():
    print("welcome to prompt engineering")

    vauge=input("Enter a vauge prompt")
    print("AI response on a vauge prompt", generate_response(vauge))

    specific=input("Enter a more specific prompt")
    print("AI response on a specific prompt", generate_response(specific))

    contextual=input("Enter a contextual prompt")
    print("AI response on a contextual prompt", generate_response(contextual))

if __name__=="__main__":
    prompt_engg_activity()