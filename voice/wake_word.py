WAKE_WORD = "assistant"

def detected(text):

    return WAKE_WORD in text.lower()