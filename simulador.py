try:
    aporte_ini = float(input('Qual seria o aporte inicial no investimento? '))
    aporte_mens = float(input('Qual seria o aporte mensal no investimento? '))
    taxa_anual_usu = float(input('Qual seria o rendimeto anual do investimento? '))
    prazo = int(input('Por quantos meses vai ficar investido? '))
except ValueError:
    print("Entrada invalida, utilize apenas numeros")

def calc_imposto(mes):
    dias = mes * 30
    if dias <= 180:
        return 0.225
    elif dias <= 360:
        return 0.2
    elif dias <= 720:
        return 0.175
    else:
        return 0.15
        

aliquota = calc_imposto(prazo)
aliquota_atual = aliquota * 100

def calc_rend(taxa_digitada):
    taxa_anual = taxa_digitada / 100
    taxa_mensal = (1 + taxa_anual) ** (1 / 12) - 1
    total_investido = aporte_ini + (aporte_mens * prazo)
    rendimento_bruto = (((1 + taxa_mensal) ** prazo) * aporte_ini) + ((((1 + taxa_mensal) ** prazo - 1) / taxa_mensal) * aporte_mens)
    lucro_bruto = rendimento_bruto - total_investido
    impostos = lucro_bruto * aliquota
    rendimento_liquido = rendimento_bruto - impostos
    return rendimento_bruto, rendimento_liquido
        

rendimento_bruto, rendimento_liquido = calc_rend(taxa_anual_usu)


print(f"O imposto pago seria de {aliquota_atual:g}% em cima dos lucros")
print(f"o rendimento bruto seria {rendimento_bruto:.2f}, e o rendimento liquido seria {rendimento_liquido:.2f}")
