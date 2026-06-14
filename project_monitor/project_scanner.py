import os

def scan_project(path):

    results = []

    for root, _, files in os.walk(path):

        for file in files:

            results.append(
                os.path.join(root, file)
            )

    return results