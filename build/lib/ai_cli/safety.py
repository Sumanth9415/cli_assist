def is_safe(command):
    # Basic safety check
    forbidden = ["rm -rf", "format", "del /s /q"]
    for ban in forbidden:
        if ban in command:
            return False
    return True
