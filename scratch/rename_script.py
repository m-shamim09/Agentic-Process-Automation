import os

def replace_in_file(file_path, old_str, new_str):
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        new_content = content.replace(old_str, new_str)
        if content != new_content:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(new_content)
            print(f"Updated {file_path}")
    except Exception as e:
        print(f"Error processing {file_path}: {e}")

def main():
    target_dir = r"c:\Users\Wajiz.pk\Downloads\Aetheris AI-main\Aetheris AI-main"
    for root, dirs, files in os.walk(target_dir):
        if '.git' in dirs:
            dirs.remove('.git')
        for file in files:
            if file.endswith(('.py', '.md', '.json', '.yaml', '.yml', '.txt', 'LICENSE')):
                file_path = os.path.join(root, file)
                replace_in_file(file_path, 'aetheris', 'aetheris')
                replace_in_file(file_path, 'Aetheris AI', 'Aetheris AI')
                replace_in_file(file_path, 'Aetheris AI', 'Aetheris AI')

if __name__ == "__main__":
    main()
