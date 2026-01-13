#!/usr/bin/env python
# -*- coding: utf-8 -*-

import json

def fix_all_issues():
    """Corrige todos los errores encontrados"""
    
    # Problema 1: Corregir 'answer' por 'respuesta_correcta' en comprension_lectora.json
    print("Corrigiendo comprension_lectora.json...")
    with open('comprension_lectora.json', 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    fixed = 0
    for q in data['preguntas']:
        if 'answer' in q and 'respuesta_correcta' not in q:
            q['respuesta_correcta'] = q['answer']
            del q['answer']
            fixed += 1
    
    with open('comprension_lectora.json', 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    
    print(f"  ✓ {fixed} pregunta(s) corregida(s)")
    
    # Problema 2: Corregir respuesta que no está en opciones en razonamiento_logico.json
    print("\nCorrigiendo razonamiento_logico.json...")
    with open('razonamiento_logico.json', 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    fixed = 0
    for q in data['preguntas']:
        if q['respuesta_correcta'] not in q['opciones']:
            # Para la pregunta 260, agregar " días"
            if q['id'] == 260:
                q['respuesta_correcta'] = "10 días"
                print(f"  ✓ Pregunta {q['id']}: Corregida a '10 días'")
                fixed += 1
    
    with open('razonamiento_logico.json', 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    
    print(f"  ✓ {fixed} pregunta(s) corregida(s)")
    
    print("\n✓ TODAS LAS CORRECCIONES COMPLETADAS")

if __name__ == '__main__':
    fix_all_issues()
