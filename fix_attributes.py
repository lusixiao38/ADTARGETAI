import os
import re

def fix_html_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    content = re.sub(r'\b(defer|async|checked)="None"', r'\1', content)
    content = re.sub(r'\b(data-[a-z-]+)="None"', r'\1', content)
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

def main():
    html_files = []
    for root, dirs, files in os.walk('.'):
        for file in files:
            if file.endswith('.html'):
                filepath = os.path.join(root, file)
                html_files.append(filepath)
    
    print(f'Found {len(html_files)} HTML files')
    
    for filepath in html_files:
        fix_html_file(filepath)
        print(f'Fixed: {filepath}')
    
    print('Done!')

if __name__ == '__main__':
    main()