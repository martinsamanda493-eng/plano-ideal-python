nome = input("Digite seu nome: ")
idade = int(input("Dgite sua idade: "))
peso = float(input("Digite seu peso: "))
altura = float(input("Qual sua altura: "))
objetivo = input("Digite aqui seu objetivo: ")

def plano_ideal(nome, idade, peso, altura, objetivo):
    if objetivo.lower() == "emagrecimento":
        print("\n Dieta de emagrecimento: ")
        print("Café da manhã: ovos mexidos + frutas")
        print("lanche: iogurte natural + chia")
        print("Almoço: salada + frango grelhado + arroz integral")
        print("Jantar: sopa leve ou salada com proteina")
        print("\n Treino para emagrecimento:")
        print("30 min de corrida")
        print("3x/semana musculação")
        print("Alongamento diário")
        
    elif objetivo.lower() == "ganho de massa":
        print("\n Dieta para ganho de massa:")
        print("Café da manhã: omelete + aveia + banana")
        print("Lanche: shake de proteína + castanhas")
        print("Almoço: arroz + feijão + carne magra + legumes")
        print("Jantar: batata doce + frango + salada")
        print("\n Treino para ganho de massa:")
        print("Musculação 5x/semana, foco em carga progressiva")
        print("Divisão de treinos: peito/tríceps, costas/bíceps, pernas, ombros")
        print("Cardio leve 1x/semana para condicionamento")
    
    elif objetivo.lower() == "definição":
        print("\n dieta para definição:")
        print("Café da manhã: iogurte natural + ganola + frutas")
        print("Lanche: whey protein + fruta")
        print("Alomoço: frango ou peixe + salada + pouco carboidrato")
        print("Jantar: proteina magra + legumes")
        print("\n Treino para definição:")
        print("Musculação 4x/semana")
        print("Cardio moderado 2x/semana (HIIT ou corrida)")
        print("Abdominais 3x/semana")
    
    else:
        print("Objetivo não reconhecido. Escolha uma das opções: emagrecimento, ganho de massa ou definição.")


plano_ideal(nome, idade, peso, altura, objetivo)


