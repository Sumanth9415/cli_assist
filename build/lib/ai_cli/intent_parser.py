def detect_intent(user_input):
    # Simple keyword-based intent detection for now
    if "create folder" in user_input:
        return "create_folder"
    elif "show files" in user_input:
        return "show_files"
    elif "where am i" in user_input:
        return "cwd"
    elif "delete" in user_input or "remove" in user_input:
        return "delete"
    elif "help" in user_input:
        return "help"
    else:
        return "unknown"
