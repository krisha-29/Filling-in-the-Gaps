import os
import re

def close_gaps(folder, prefix, extension):
    files = []

    pattern = re.compile(rf"{prefix}(\d+){extension}")

    for filename in os.listdir(folder):
        match = pattern.match(filename)
        if match:
            number = int(match.group(1))
            files.append((number, filename))

    files.sort()

    expected = 1
    for actual, filename in files:
        if actual != expected:
            new_name = f"{prefix}{str(expected).zfill(3)}{extension}"
            old_path = os.path.join(folder, filename)
            new_path = os.path.join(folder, new_name)
            os.rename(old_path, new_path)
        expected += 1

# Example
close_gaps(
    r"D:\Learn\Python\Books\2 Automate the Boring Stuff with Python — Al Sweigart\Projects\SpamFiles",
    "spam",
    ".txt"
)

