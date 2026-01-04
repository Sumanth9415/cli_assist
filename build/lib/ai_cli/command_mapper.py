import os
import platform

def map_command(intent, user_input):
    is_windows = os.name == 'nt'
    
    if intent == "create_folder":
        # Extract folder name
        parts = user_input.split("create folder")
        if len(parts) > 1:
            folder_name = parts[1].strip()
            return f"mkdir {folder_name}"
    elif intent == "show_files":
        if is_windows:
            return "dir /s"
        return "ls -R" 
    elif intent == "cwd":
        if is_windows:
            return "cd"
        return "pwd"
    elif intent == "delete":
        # extract filename
        # assuming format "delete <filename>"
        parts = user_input.replace("delete", "").replace("remove", "").strip().split()
        if parts:
            filename = parts[0]
            if is_windows:
                return f"del {filename}"
            return f"rm {filename}"
    elif intent == "help":
        return "HELP_MESSAGE"
    
    return None
