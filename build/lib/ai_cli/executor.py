import subprocess

def execute(command):
    try:
        # Using shell=True for simplicity in prototype, consider security later
        # In PowerShell, 'ls' is an alias for Get-ChildItem, 'pwd' is an alias for Get-Location
        if command == "pwd":
            # subprocess.run(["pwd"], shell=True) might fail on Windows cmd, but works in PS
            # better to use python os for cwd? No, user wants command execution.
            # let's just run it.
            pass
            
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        if result.returncode == 0:
            return result.stdout
        else:
            return f"Error: {result.stderr}"
    except Exception as e:
        return f"Execution failed: {str(e)}"
