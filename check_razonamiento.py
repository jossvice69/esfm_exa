import json

with open('razonamiento_logico.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

print('=== razonamiento_logico.json ===')
total = len(data['preguntas'])
print('Total questions:', total)

issues = []
for i, q in enumerate(data['preguntas'], 1):
    if 'respuesta_correcta' not in q:
        issues.append('Q' + str(i) + ': Missing respuesta_correcta')
    elif 'opciones' not in q:
        issues.append('Q' + str(i) + ': Missing opciones')
    elif q['respuesta_correcta'] not in q['opciones']:
        issues.append('Q' + str(i) + ': Answer not in options')
    
    if 'pregunta' not in q:
        issues.append('Q' + str(i) + ': Missing pregunta')
    if 'sustento' not in q:
        issues.append('Q' + str(i) + ': Missing sustento')

if issues:
    print('Found', len(issues), 'issues:')
    for issue in issues:
        print('  ', issue)
else:
    print('OK: No issues found')
