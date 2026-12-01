class NotaInvalidaError(Exception):
    pass


def registrar_nota(nota):
    valor = 0
    try:
        valor = float(nota)
        if valor <= 0 or valor > 10:
            raise NotaInvalidaError(f'Nota {nota} fora do intervalo')

    except (ValueError, TypeError) as vte:
        print(f"Nota {nota} invalido")
    return valor

#Principal
notas = ["9.0", "5.0", "a","-1",None]
notas_validas = []
contador = 0
for n in notas:
    try:
        notas_validas.append(registrar_nota(n))
    except NotaInvalidaError as e:
        contador += 1
        print(e)
print(notas_validas)
print(f"Média: {sum(notas_validas)/(len(notas_validas)-contador)}")