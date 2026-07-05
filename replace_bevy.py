import os
import re

BEVY_REGEX = re.compile(r'\b(Bevy|BEVY)\b')

def process_html_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    def replace_in_text(match):
        return 'ADTARGET AI'
    
    def replace_safe_attrs(match):
        attr_name = match.group(1)
        attr_value = match.group(2)
        if attr_value:
            new_value = BEVY_REGEX.sub(replace_in_text, attr_value)
            return f'{attr_name}="{new_value}"'
        else:
            return attr_name
    
    content = BEVY_REGEX.sub(replace_in_text, content)
    
    safe_attrs_pattern = re.compile(r'\b(content|title|alt|aria-label|aria-labelledby)="([^"]*)"', re.IGNORECASE)
    content = safe_attrs_pattern.sub(replace_safe_attrs, content)
    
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
        process_html_file(filepath)
        print(f'Processed: {filepath}')
    
    print('Done!')

if __name__ == '__main__':
    main()