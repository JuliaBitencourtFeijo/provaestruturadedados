Sistema de Controle de Frota

Projeto em Python para gerenciar diferentes tipos de veículos, aplicando os princípios de Programação Orientada a Objetos (POO).

Estrutura do Projeto

Classe Base — Veiculo
Contém os atributos e métodos comuns a todos os veículos da frota.

Atributos:
- marca  
- modelo  
- ano_fabricacao  
- chassi  
- cor  
- quilometragem  

Subclasse — CarroPasseio
Herdada de Veiculo, representa carros de passeio.

Atributos adicionais:
- numero_portas  
- tipo_combustivel  

Subclasse — CaminhaoCarga
Herdada de Veiculo, representa caminhões de carga.

Atributos adicionais:
- capacidade_toneladas  
- eixos 