from Veiculo import Veiculo
from CarroPasseio import CarroPasseio
from CaminhaoCarga import CaminhaoCarga


if __name__ == "__main__":
    carro = CarroPasseio("Volkswagen", "Gol", 2017, "CHS6666", "Prata", 89000, 4, "Gasolina")
    caminhao = CaminhaoCarga("Scania", "P340", 2016, "CHS2020", "Branco", 210000, 30.0, 8)

    print(" CARRO DE PASSEIO")
    carro.exibir_informacoes(True)
    carro.registrar_manutencao("Troca de filtros", 400)
    carro.calcular_depreciacao(2, 0.06)

    print("CAMINHÃO DE CARGA")
    caminhao.exibir_informacoes(True)
    caminhao.registrar_manutencao("Revisão completa", 2500)
    caminhao.registrar_vistoria("Inspeção semestral", 150)