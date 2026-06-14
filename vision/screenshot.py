from pathlib import Path

def capture():

    screenshot_path = (
        Path("data/screenshots")
        / "latest.png"
    )

    return screenshot_path