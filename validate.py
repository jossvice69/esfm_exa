import json

files = ['comprension_lectora.json', 'razonamiento_logico.json', 'conocimientos_generales.json', 'habilidades_socioemocionales.json']

for file in files:
    print(f'\n=== {file} ===')
    try:
        with open(file, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        issues = []
        for i, q in enumerate(data['preguntas']):
            if 'respuesta_correcta' not in q:
                issues.append(f'Q{i+1}: Missing respuesta_correcta')
            if 'opciones' not in q:
                issues.append(f'Q{i+1}: Missing opciones')
            if 'pregunta' not in q:
                issues.append(f'Q{i+1}: Missing pregunta')
            if 'respuesta_correcta' in q and 'opciones' in q:
                if q['respuesta_correcta'] not in q['opciones']:
                    issues.append(f'Q{i+1}: Respuesta correcta no esta en opciones')
        
        if issues:
            print(f'Found {len(issues)} issues:')
            for issue in issues[:10]:
                print(f'  {issue}')
            if len(issues) > 10:
                print(f'  ... and {len(issues)-10} more')
        else:
            print(f'OK: All {len(data["preguntas"])} questions are valid')
    except Exception as e:
        print(f'Error: {e}')
