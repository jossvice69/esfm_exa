import json
import os

files = ['comprension_lectora.json', 'razonamiento_logico.json', 'conocimientos_generales.json', 'habilidades_socioemocionales.json']

for f in files:
    if os.path.exists(f):
        try:
            with open(f, 'r', encoding='utf-8') as file:
                data = json.load(file)
            print(f'{f}: OK - {len(data.get("preguntas", []))} preguntas')
        except json.JSONDecodeError as e:
            print(f'{f}: ERROR - JSON inválido: {e}')
        except Exception as e:
            print(f'{f}: ERROR - {e}')
    else:
        print(f'{f}: ERROR - Archivo no encontrado')