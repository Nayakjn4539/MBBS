import os
import re

# Configuration
ROOT_DIR = "/storage/emulated/0/Anomaly-Website/MBBS"
EXCLUSIONS = ["Essentials", "Tables", "Templates(templater)"]

# Mapping: { "old_pattern": "new_string" }
REPLACEMENTS = {
    r"\[\[ATP\]\]": "[[Adenosine Triphosphate|ATP]]",
    # Add more here
}

def is_excluded(path):
    for exc in EXCLUSIONS:
        if exc in path:
            return True
    if any(part.startswith('.') for part in path.split(os.sep)):
        return True
    return False

def process_file(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    original_content = content
    for pattern, replacement in REPLACEMENTS.items():
        # Handle Table Exception: if line has |, escape the pipe in replacement if needed
        # This is a simple version; complex logic can be added here
        content = re.sub(pattern, replacement, content)
    
    if content != original_content:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Updated: {file_path}")

def main():
    for root, dirs, files in os.walk(ROOT_DIR):
        if is_excluded(root):
            continue
        for file in files:
            if file.endswith('.md'):
                process_file(os.path.join(root, file))

if __name__ == "__main__":
    main()
