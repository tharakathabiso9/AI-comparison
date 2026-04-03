import nltk
from nltk.chat.util import Chat, reflections

pairs = [
        [r"Hello", ["hi"]],
        [r"I feel (.*)",["why do you feel %1?tell me more"]],
        [r"my name is (.*)",["nice to  know you %1"]],
        [r"I need more(.*)",["why  do you need more %1"]],
        [r"my mom is (.*)",["How does that make you feel"]],
        [r"quit",["goodbye"]]
        ]

chatbot = Chat(pairs, reflections)

def get_eliza_response(user_input: str) -> str:
    return eliza_chatbot.respond(user_input)

if __name__ == "__main__":
    print("ELIZA Chatbot")
    print("Type 'quit' to stop.\n")
    chatbot.converse()