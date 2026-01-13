import json
import re

# Read the file as text
with open('razonamiento_logico.json', 'r', encoding='utf-8') as f:
    content = f.read()

# Remove [cite_start] and [cite: ...] patterns
content = re.sub(r'\s*\[cite_start\]\s*', '', content)
content = re.sub(r'\s*\[\s*cite:\s*[^\]]*\]', '', content)

# Parse and re-save as valid JSON
try:
    data = json.loads(content)
    with open('razonamiento_logico.json', 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print('Success! Total questions:', len(data['preguntas']))
except json.JSONDecodeError as e:
    print('JSON Error:', e)
