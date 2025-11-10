from imc import * 
def test_imc():  
    assert calcular_imc(70,1.75) == 22.86 
    assert calcular_imc(53,1.75) == 17.31 
    """ 53/(1,75^2) Sem arredondamento teria que dar 17,3061,
      mas como o resutado deu 17.31 sei que está arredondando  """
    assert calcular_imc(80,1.72) == 27.04
    assert calcular_imc(70, 0) == "Valor menor que zero "

def test_classificar_imc(): 
    assert classificar_imc(17.9) == "Abaixo do peso"
    assert classificar_imc(22.0) == "Peso normal"
    assert classificar_imc(27.3) == "Sobrepeso"
    assert classificar_imc(33.0) == "Obesidade grau I"
    assert classificar_imc(37.0) == "Obesidade grau II"
    assert classificar_imc(45.0) == "Obesidade grau III"