import os

def fix_corrupted_yaml(vault_root):
    print("Pass 2: Scanning for and fixing broken tag arrays...")
    files_modified = 0
    
    for root, dirs, files in os.walk(vault_root):
        # Ignore hidden directories like .obsidian
        dirs[:] = [d for d in dirs if not d.startswith('.')]
        if "Ghostlinks" in root:
            continue
            
        for file in files:
            if file.startswith('.'):
                continue
                
            if file.endswith(".md"):
                file_path = os.path.join(root, file)
                try:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        lines = f.readlines()
                    
                    changed = False
                    new_lines = []
                    in_frontmatter = False
                    frontmatter_dash_count = 0
                    in_broken_block = False
                    
                    for line in lines:
                        # Keep track of when we are inside the YAML frontmatter
                        if line.strip() == '---':
                            frontmatter_dash_count += 1
                            if frontmatter_dash_count == 1:
                                in_frontmatter = True
                            elif frontmatter_dash_count >= 2:
                                in_frontmatter = False
                        
                        if in_frontmatter:
                            # 1. Look for a stray opening bracket
                            if line.strip() == '[':
                                # Check if the line immediately before it was our empty tags
                                last_line = new_lines[-1].strip() if new_lines else ""
                                if 'tags: []' in last_line:
                                    in_broken_block = True
                                    changed = True
                                    continue # Skip this `[` line
                            
                            # 2. If we are actively deleting the broken block...
                            if in_broken_block:
                                if line.strip() == ']':
                                    in_broken_block = False # Turn off deletion when we hit the end
                                continue # Skip all items inside the block and the `]` itself
                                
                        # Keep the line if it wasn't skipped
                        new_lines.append(line)
                        
                    # Only overwrite the file if we actually found and fixed a broken block
                    if changed:
                        with open(file_path, 'w', encoding='utf-8') as f:
                            f.writelines(new_lines)
                        files_modified += 1
                        
                except Exception as e:
                    print(f"Error processing {file_path}: {e}")

    print("\n================ REPORT ================")
    print(f"Corrupted Files Fixed: {files_modified}")
    print("========================================")

if __name__ == "__main__":
    vault_root = os.path.expanduser("~/storage/shared/Obsidian/MBBS/")
    fix_corrupted_yaml(vault_root)
    