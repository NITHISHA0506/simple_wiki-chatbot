import wikipedia
import random

greetings = ["Hey there! ", "Hello! How’s it going?", "Hiya!"]
how_are_you = ["I'm doing great, thanks! How about you?", "Feeling awesome today!", "All good here! What about you?"]

def wiki_chatbot():
    print("Hi! I'm Wiki , your friendly chatbot!")
    print("You can ask me anything, or type 'bye' to exit.\n")

    while True:
        user_input = input("You: ").lower()

        if "bye" in user_input:
            print("Wiki: Goodbye! It was nice chatting with you! ")
            break

        elif any(g in user_input for g in ["hello", "hi", "hey"]):
            print("Wiki:", random.choice(greetings))

        elif "how are you" in user_input:
            print("Wiki:", random.choice(how_are_you))

        else:
            try:
        
                summary = wikipedia.summary(user_input, sentences=2)
                print("Wiki:", summary)
            except wikipedia.exceptions.DisambiguationError as e:
                print("Wiki: Hmm, that could mean multiple things. Did you mean one of these?")
                print(e.options[:5]) 
            except wikipedia.exceptions.PageError:
                print("Wiki: Oops, I couldn’t find anything about that . Can you ask something else?")
            except Exception as e:
                print("Wiki: Hmm, something went wrong ", e)

wiki_chatbot()
