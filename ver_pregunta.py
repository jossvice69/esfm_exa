import json
data = json.load(open('razonamiento_logico.json', 'r', encoding='utf-8'))
q = data['preguntas'][259]
print("PREGUNTA 260")
print("=" * 60)
print("Pregunta:", q['pregunta'][:100])
print("\nRespuesta correcta:", q['respuesta_correcta'])
print("\nOpciones:")
for i, op in enumerate(q['opciones']):
    print(f"  {i+1}. {op}")
