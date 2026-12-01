entradas = ['10', 'abc', '7.5', '', '42', None]
convertidos = []
rejeitados = []

for i in entradas:
    try:
        convertidos.append(float(i))
    except TypeError as tye:
        rejeitados.append(i)
    except ValueError as vae:
        rejeitados.append(i)
print(convertidos, "\n", rejeitados)