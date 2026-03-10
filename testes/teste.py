lutadores = [
    {"nome": "Carlos Pitbull", "peso": 54, "idade": 14, "lutas": 5},
    {"nome": "Machadinho", "peso": 52, "idade": 15, "lutas": 9},
    {"nome": "Gervonta Davis", "peso": 60, "idade": 16, "lutas": 7},
    {"nome": "Rafael Fraga", "peso": 57, "idade": 15, "lutas": 3},
    {"nome": "Gabriel Ford", "peso": 60, "idade": 22, "lutas": 0},
    {"nome": "Ezequiel Cabeça de martelo", "peso": 62, "idade": 24, "lutas": 1},
    {"nome": "Ana esmaga cranio", "peso": 58, "idade": 20, "lutas": 10},
    {"nome": "Isadora golpe baixo", "peso": 48, "idade": 15, "lutas": 10},
]


def encontrar_adversario(peso_usuario, idade_usuario, lutas_usuario):

    candidatos = []

    for lutador in lutadores:
        cond_peso = abs(lutador["peso"] - peso_usuario) <= 3
        cond_idade = abs(lutador["idade"] - idade_usuario) <= 2
        cond_lutas = abs(lutador["lutas"] - lutas_usuario) <= 5

        if cond_peso and cond_idade and cond_lutas:
            candidatos.append(lutador)

    if not candidatos:
        return "Nenhum adversário compatível encontrado."


    candidatos.sort(key=lambda l: (
        abs(l["peso"] - peso_usuario) +
        abs(l["idade"] - idade_usuario) +
        abs(l["lutas"] - lutas_usuario)
    ))

    resultado = "Adversários compatíveis:\n"
    for adv in candidatos:
        resultado += (
            f"\n- {adv['nome']}"
            f" | {adv['peso']}kg"
            f" | {adv['idade']} anos"
            f" | {adv['lutas']} lutas"
        )

    resultado += f"\n\nMelhor compatível: {candidatos[0]['nome']}"
    return resultado



try:
    peso = float(input("Seu peso: "))
    idade = int(input("Sua idade: "))
    lutas = int(input("Quantas lutas você já tem? "))
    print("\n" + encontrar_adversario(peso, idade, lutas))
except ValueError:
    print("Digite apenas números!")
        