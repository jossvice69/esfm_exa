import json
import random

# Cargar el JSON
with open('razonamiento_logico.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# Agrupar preguntas por categoría
preguntas_por_categoria = {}
for pregunta in data['preguntas']:
    cat = pregunta['categoria']
    if cat not in preguntas_por_categoria:
        preguntas_por_categoria[cat] = []
    preguntas_por_categoria[cat].append(pregunta)

# Mostrar categorías y cantidad
print("Categorías encontradas:")
for cat, preguntas in preguntas_por_categoria.items():
    print(f"- {cat}: {len(preguntas)} preguntas")

# Seleccionar 10 aleatorias de cada categoría
preguntas_seleccionadas = []
for cat, preguntas in preguntas_por_categoria.items():
    seleccionadas = random.sample(preguntas, min(10, len(preguntas)))
    preguntas_seleccionadas.extend(seleccionadas)

# Crear nuevo JSON con las preguntas seleccionadas
nuevo_data = {
    "area": data['area'],
    "bloque": data['bloque'],
    "preguntas": preguntas_seleccionadas
}

# Guardar en nuevo archivo
with open('razonamiento_logico_30.json', 'w', encoding='utf-8') as f:
    json.dump(nuevo_data, f, ensure_ascii=False, indent=2)

print(f"\n✓ Se seleccionaron {len(preguntas_seleccionadas)} preguntas")
print(f"✓ Archivo guardado como: razonamiento_logico_30.json")
