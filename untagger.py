import os
import re

def clean_tags(vault_root):
    print("Scanning and cleaning all tag formats from files...")
    files_modified = 0
    total_tags_removed = 0
    
    # UPDATED REGEX: Catches "# tags:", "# **tags:**", "## Tags:", etc.
    # It allows for optional asterisks (?:\*\*)? and ignores case.
    header_tags_pattern = re.compile(r'^#+\s*(?:\*\*)?tags:(?:\*\*)?\s*(#.*)?$', re.IGNORECASE)

    for root, dirs, files in os.walk(vault_root):
        # Ignore hidden folders
        dirs[:] = [d for d in dirs if not d.startswith('.')]
        
        if "Ghostlinks" in root:
            continue
            
        for file in files:
            # Ignore hidden files
            if file.startswith('.'):
                continue
                
            if file.endswith(".md"):
                file_path = os.path.join(root, file)
                try:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        lines = f.readlines()
                    
                    changed = False
                    new_lines = []
                    in_tags_block = False
                    
                    for line in lines:
                        # 1. Check for Header-style tags (e.g., # tags: #tag1)
                        if header_tags_pattern.match(line.strip()):
                            changed = True
                            total_tags_removed += 1
                            continue # Skip appending this line (effectively deleting it)

                        # 2. Handle YAML-style tag blocks (your existing logic)
                        if in_tags_block:
                            if re.match(r'^\s*-\s+', line):
                                total_tags_removed += 1
                                continue
                            else:
                                in_tags_block = False
                        
                        if line.startswith("tags:"):
                            changed = True
                            if "[" in line and "]" in line:
                                match = re.search(r'tags:\s*\[(.*?)\]', line)
                                if match and match.group(1).strip():
                                    num_tags = len([t for t in match.group(1).split(',') if t.strip()])
                                    total_tags_removed += num_tags
                                new_lines.append("tags: []\n")
                            else:
                                in_tags_block = True
                                new_lines.append("tags: []\n")
                            continue
                            
                        # If the line isn't a tag, keep it
                        new_lines.append(line)
                        
                    # Only write to the file if a change was actually made
                    if changed:
                        with open(file_path, 'w', encoding='utf-8') as f:
                            f.writelines(new_lines)
                        files_modified += 1
                        print(f"Cleaned: {file}")
                        
                except Exception as e:
                    print(f"Error processing {file_path}: {e}")

    print("\n================ REPORT ================")
    print(f"Files Modified: {files_modified}")
    print(f"Total Tag Lines/Instances Removed: {total_tags_removed}")
    print("========================================")

if __name__ == "__main__":
    # Path explicitly set for Android storage
    vault_root = os.path.expanduser("~/storage/shared/Obsidian/MBBS/")
    
    if os.path.exists(vault_root):
        clean_tags(vault_root)
    else:
        print(f"Directory not found: {vault_root}")
        print("Tip: If running on Termux, ensure you have run 'termux-setup-storage' first.")
        