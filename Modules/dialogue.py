def dialogue_response(text):

    text = text.lower()


    if text in ["hi", "hello", "hey"]:
        return "Hello! I am your QA chatbot."


    if "your name" in text:
        return "I am an Intelligent QA Chatbot."


    if "thank" in text:
        return "You're welcome!"


    if text == "bye":
        return "Goodbye!"


    return None