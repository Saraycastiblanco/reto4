M1 = [
    [5.62, 2.33, 1.97, 4.78, 4.21, 1.64, 4.26],
    [2.09, 7.12, 7.13, 3.62, 1.87, 4.11, 2.14],
    [5.09, 3.19, 5.17, 4.5, 4.99, 3.21, 5.24]
]

M2 = [
    [63, 58, 42, 64, 46, 45, 62],
    [72, 42, 53, 77, 77, 43, 56],
    [59, 56, 58, 67, 48, 79, 49]
]


orden_categorias = ["no apto", "marginalmente apto", "moderadamente apto", "sumamente apto"]


def clasificar_materia(valor):
    if valor > 5:
        return "sumamente apto"
    elif 3 <= valor <= 5:
        return "moderadamente apto"
    elif 3 <= valor < 4:
        return "marginalmente apto"
    else:
        return "no apto"

def clasificar_p2o5(valor):
    if valor > 69:
        return "sumamente apto"
    elif 56 <= valor <= 69:
        return "moderadamente apto"
    elif 46 <= valor < 57:
        return "marginalmente apto"
    else:
        return "no apto"

categorias_finales = []
conteo_global = {conteo: 0 for conteo in orden_categorias}

for i in range(len(M1)):  
    categorias_zona = []
    for j in range(len(M1[i])):  
        categoria_m1 = clasificar_materia(M1[i][j])
        categoria_m2 = clasificar_p2o5(M2[i][j])

        
        if orden_categorias.index(categoria_m1) < orden_categorias.index(categoria_m2):
            cat_final = categoria_m1
        else:
            cat_final = categoria_m2

        categorias_zona.append(cat_final)
        conteo_global[cat_final] += 1

    categorias_finales.append(categorias_zona)


print(" ".join(str(conteo_global[cat]) for cat in orden_categorias))


for categorias_zona in categorias_finales:
    conteo_zona = {cat: categorias_zona.count(cat) for cat in orden_categorias}
    max_cantidad = max(conteo_zona.values())
    max_categorias = [cat for cat, cnt in conteo_zona.items() if cnt == max_cantidad]
    mejor_max = max(max_categorias, key=lambda x: orden_categorias.index(x))
    print(mejor_max, end="," if categorias_zona != categorias_finales[-1] else "\n")


for categorias_zona in categorias_finales:
    conteo_zona = {cat: categorias_zona.count(cat) for cat in orden_categorias}
    min_cantidad = min(cnt for cnt in conteo_zona.values() if cnt > 0)  
    min_categorias = [cat for cat, cnt in conteo_zona.items() if cnt == min_cantidad]
    mejor_min = max(min_categorias, key=lambda x: orden_categorias.index(x))
    print(mejor_min, end="," if categorias_zona != categorias_finales[-1] else "\n")
