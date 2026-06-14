from assistant.agent import CodingAssistant

def test_agent():

    agent = CodingAssistant()

    response = agent.process(
        "hello"
    )

    assert response