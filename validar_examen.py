#!/usr/bin/env python
# -*- coding: utf-8 -*-

import json
import os
from pathlib import Path

def validate_json_structure(file_path):
    """Valida la estructura de un archivo JSON"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        if 'preguntas' not in data:
            return False, "Falta el campo 'preguntas'"
        
        if not isinstance(data['preguntas'], list):
            return False, "'preguntas' no es una lista"
        
        # Validar cada pregunta
        for i, q in enumerate(data['preguntas']):
            if 'id' not in q:
                return False, f"Pregunta {i+1}: Falta 'id'"
            if 'pregunta' not in q:
                return False, f"Pregunta {i+1}: Falta 'pregunta'"
            if 'opciones' not in q:
                return False, f"Pregunta {i+1}: Falta 'opciones'"
            if 'respuesta_correcta' not in q:
                return False, f"Pregunta {i+1}: Falta 'respuesta_correcta'"
            if 'categoria' not in q:
                return False, f"Pregunta {i+1}: Falta 'categoria'"
            
            # Verificar que la respuesta correcta está en las opciones
            if q['respuesta_correcta'] not in q['opciones']:
                return False, f"Pregunta {i+1}: Respuesta correcta no está en opciones"
        
        return True, f"✓ {len(data['preguntas'])} preguntas validadas"
    
    except json.JSONDecodeError as e:
        return False, f"Error JSON: {str(e)}"
    except Exception as e:
        return False, f"Error: {str(e)}"

# Archivos a validar
json_files = [
    'comprension_lectora.json',
    'razonamiento_logico.json',
    'conocimientos_generales.json',
    'habilidades_socioemocionales.json'
]

print("=" * 60)
print("VALIDACIÓN COMPLETA DEL EXAMEN")
print("=" * 60)

all_valid = True
for json_file in json_files:
    if os.path.exists(json_file):
        valid, message = validate_json_structure(json_file)
        status = "✓" if valid else "✗"
        print(f"{status} {json_file:40} {message}")
        if not valid:
            all_valid = False
    else:
        print(f"✗ {json_file:40} ARCHIVO NO ENCONTRADO")
        all_valid = False

# Validar archivos HTML/JS/CSS
print("\n" + "=" * 60)
print("VALIDACIÓN DE ARCHIVOS WEB")
print("=" * 60)

web_files = ['index.html', 'script.js', 'style.css']
for web_file in web_files:
    if os.path.exists(web_file):
        size = os.path.getsize(web_file)
        print(f"✓ {web_file:40} ({size} bytes)")
    else:
        print(f"✗ {web_file:40} ARCHIVO NO ENCONTRADO")
        all_valid = False

print("\n" + "=" * 60)
if all_valid:
    print("✓ REVISIÓN COMPLETADA: TODOS LOS ARCHIVOS SON VÁLIDOS")
else:
    print("✗ REVISIÓN COMPLETADA: ERRORES ENCONTRADOS")
print("=" * 60)
