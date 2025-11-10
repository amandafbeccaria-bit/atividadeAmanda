def calcular_eficiencia(potencia_saida, potencia_entrada):
    """"Calcula a eficiencia percentual de um motor eletrico """
    if potencia_entrada <= 0:
        return "Potencia de entrada deve ser maior que zero."
    eficiencia = (potencia_saida/ potencia_entrada) * 100
    return round(eficiencia,2)

def classificar_eficiencia(eficiencia): 
    """" Classificar a eficiencia onforme padrões simplificados( didáticos): 
    - Abaixo de 80% -> IE1 (Baixa eficiencia)
    - Entre 80% e 89.9% -> IE2 (Eficiencia média)
    - 90% ou mais -> IE3 (Alta eficiencia)"""
    if eficiencia < 80 : 
        return "IE1 - Baixa eficiência "
    if eficiencia < 90 : 
        return "IE2 - Eficiência média"
    else: 
        return "IE3 - Alta eficiência média"


def analise_motor(potencia_saida, potencia_entrada):
    """ Função principla: Retorna dicionário com os resultados"""
    eficiencia = calcular_eficiencia(potencia_saida, potencia_entrada)
    classificacao = classificar_eficiencia(eficiencia)
    return {
        "potencia_saida": potencia_saida,
        "potencia_entrada":potencia_entrada,
        "eficiencia": eficiencia,
        "classificacao": classificacao,

    }