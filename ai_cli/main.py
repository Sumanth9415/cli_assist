import sys
from .intent_parser import detect_intent_and_entities
from .command_mapper import map_command
from .executor import execute
from .safety import is_safe

def main():
    if len(sys.argv) > 1:
        user_input = " ".join(sys.argv[1:])
    else:
        try:
            user_input = input("AI-CLI> ")
        except EOFError:
            return

    intent, entities = detect_intent_and_entities(user_input)
    # print(f"[DEBUG] Intent: {intent}, Entities: {entities}") 
    
    command = map_command(intent, user_input, entities)

    if not command:
        print("❌ Could not understand the command")
        return

    if command == "HELP_MESSAGE":
        print("🤖 AI CLI Help:")
        print("  - create folder <name>: Create a new folder")
        print("  - show files: List files in current directory")
        print("  - where am i: Show current working directory")
        print("  - delete <name>: Delete a file")
        print("  - read <file>: Show content of a file")
        print("  - copy <source> to <dest>: Copy a file")
        print("  - move <source> to <dest>: Move a file")
        return

    if not is_safe(command):
        print("🚨 Unsafe command blocked")
        return

    # Delete confirmation
    if command.strip().startswith("del ") or command.strip().startswith("rm "):
        response = input(f"⚠️  Are you sure you want to execute '{command}'? (y/n): ")
        if response.lower() != 'y':
            print("🚫 Operation cancelled")
            return

    print(f"🤖 Executing: {command}")
    print(execute(command))

if __name__ == "__main__":
    main()
