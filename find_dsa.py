import os

for root, dirs, files in os.walk('.'):
    if '.git' in root or '.agents' in root or 'node_modules' in root:
        continue
    for file in files:
        if file.endswith(('.html', '.js', '.css')):
            path = os.path.join(root, file)
            with open(path, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
            for line_no, line in enumerate(content.split('\n'), 1):
                if 'dsa' in line.lower():
                    print(f"{file}:{line_no}: {line.strip()}")
