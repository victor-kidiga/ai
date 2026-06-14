from assistant.memory import Memory

def test_memory():

    memory = Memory()

    memory.add(
        "user",
        "hello"
    )

    assert (
        len(memory.get_history())
        == 1
    )