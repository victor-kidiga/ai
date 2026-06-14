from assistant.memory import Memory

class CodingAssistant:

    def __init__(self):
        self.memory = Memory()

    def start(self):
        print("Coding Assistant Started")

        while True:
            user_input = input("You: ")

            if user_input.lower() == "exit":
                break

            response = self.process(user_input)

            print(f"Assistant: {response}")

    def process(self, message):

        self.memory.add("user", message)

        response = (
            f"I received: {message}"
        )

        self.memory.add(
            "assistant",
            response
        )

        return response