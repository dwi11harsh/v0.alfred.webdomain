import json

class PycodeString:

    def pycode_run_command(self, command: str, path: str) -> str:
        """
        python script for raw command to run raw commands
        """
        python_code = f"""
import subprocess
import os
os.chdir('{path}')
result = subprocess.run(
{repr(command.split())},
    capture_output=True,
    text=True,
    shell=False
)
print("STDOUT:")
print(result.stdout)
if result.stderr:
    print("\\nSTDERR:")
    print(result.stderr)
print(f"\\nReturn code: {{result.returncode}}")
    """
        return python_code

    def pycode_write_file(self, path:str, escaped_content: str) -> str:
        """
        python script for raw command to write to a file
        """
        python_code = f"""
import os
import json

# Ensure directory exists
dir_path = os.path.dirname({json.dumps(path)})
os.makedirs(dir_path, exist_ok=True)

# Write file
with open({json.dumps(path)}, 'w', encoding='utf-8') as f:
    f.write({escaped_content})

print(f"✓ Written: {json.dumps(path)}")
    """
        return python_code

    def pycode_read_file(self, full_path:str) -> str:
        python_code = f"""
with open({json.dumps(full_path)}, 'r', encoding='utf-8') as f:
    content = f.read()
print(content)
"""
        return python_code

    def pycode_list_files(self, dir:str) -> str:
        """
        python script for getting all files inside `dir`
        """
        python_code = f"""
import os
import json

def list_files(path):
files = []
for root, dirs, filenames in os.walk(path):
    # Skip node_modules and .git
    dirs[:] = [d for d in dirs if d not in ['node_modules', '.git', '.next', 'dist', 'build']]
    for filename in filenames:
        rel_path = os.path.relpath(os.path.join(root, filename), path)
        files.append(rel_path)
    return files

files = list_files("${dir}")
print(json.dumps(files))
        """
        return python_code

    def pycode_install_packages(self, packages: list[str], flags: str) -> str:
        """
        python script to install npm packages
        """
        python_code = f"""
import subprocess
import os

os.chdir('/app')

# Install packages
command = ['npm', 'install']
if {repr(flags)}:
    command.append({repr(flags)})
command.extend({repr(packages)})

result = subprocess.run(
    command,
    capture_output=True,
    text=True
)

print("STDOUT:")
print(result.stdout)
if result.stderr:
    print("\\nSTDERR:")
    print(result.stderr)
print(f"\\nReturn code: {{result.returncode}}")
        """
        return python_code