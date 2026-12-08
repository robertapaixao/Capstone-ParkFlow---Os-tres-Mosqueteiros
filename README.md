# ParkFlow – Sistema de Gerenciamento de Estacionamento

## 1. Sobre o projeto

O **ParkFlow** é um sistema desenvolvido em Python para realizar o gerenciamento de um estacionamento com capacidade para dez veículos.

O objetivo do projeto é facilitar o controle de entrada e saída de veículos, organizar as vagas disponíveis e registrar as movimentações realizadas durante a execução do programa.

O sistema funciona por meio de um menu no terminal e armazena as informações somente durante a sessão atual de execução.

## 2. Funcionalidades

O ParkFlow possui as seguintes funcionalidades:

- **Controle de vagas:** gerenciamento de dez vagas de estacionamento.
- **Consulta de vagas:** identificação das vagas livres e ocupadas.
- **Entrada de veículos:** registro de veículos por meio da placa.
- **Atribuição automática:** direcionamento do veículo para a primeira vaga disponível.
- **Validação de placas:** impede o cadastro duplicado de veículos estacionados.
- **Consulta de localização:** permite localizar um veículo pela placa.
- **Saída de veículos:** registra a saída e libera a vaga correspondente.
- **Histórico de movimentações:** apresenta os registros de entrada e saída.
- **Validação de operações:** identifica placas vazias, veículos inexistentes e estacionamento lotado.

## 3. Tecnologias utilizadas

- Python 3
- Git
- GitHub

## 4. Requisitos para execução

Para executar o projeto, é necessário ter:

- Python 3 instalado.
- Um editor de código ou terminal.
- Git (opcional, para trabalhar com o repositório).

Não é necessário instalar bibliotecas externas.

## 5. Como executar o projeto

**1. Clone o repositório:**

```bash
git clone https://github.com/robertapaixao/Capstone-ParkFlow---Os-tres-Mosqueteiros.git
```

**2. Entre na pasta do projeto:**

```bash
cd Capstone-ParkFlow---Os-tres-Mosqueteiros
```

**3. Execute o programa:**

```bash
python3 main.py
```

## 6. Menu do sistema

Ao iniciar o programa, será apresentado o seguinte menu:

```text
===== PARKFLOW =====
1 - Consultar vagas
2 - Entrada de veículo
3 - Consultar localização
4 - Saída de veículo
5 - Histórico de movimentações
0 - Sair
```

O usuário poderá selecionar uma opção para realizar as operações do estacionamento.

## 7. Organização do projeto

```text
Capstone-ParkFlow---Os-tres-Mosqueteiros/
│
├── main.py
└── README.md
```

## 8. Organização dos Sprints

O desenvolvimento foi planejado em três Sprints:

### Sprint 1 – Estruturação e planejamento

- Definição dos requisitos.
- Organização inicial do projeto.
- Planejamento das funcionalidades.
- Criação do menu principal.

### Sprint 2 – Desenvolvimento das funcionalidades principais

- Implementação do controle das dez vagas.
- Registro de entrada dos veículos.
- Atribuição automática de vagas.
- Consulta de vagas e localização.

### Sprint 3 – Finalização, testes e integração

- Implementação da saída de veículos.
- Liberação automática das vagas.
- Histórico de movimentações.
- Validação de operações.
- Testes e correções.
- Preparação da versão final.

## 9. Testes do sistema

Foram definidos cenários de teste para verificar o funcionamento das funcionalidades:

| Cenário | Resultado esperado |
|---|---|
| Entrada com vaga disponível | Registrar veículo |
| Placa já estacionada | Impedir duplicidade |
| Estacionamento lotado | Informar ausência de vagas |
| Consulta de placa ativa | Mostrar localização |
| Saída de veículo | Liberar vaga |
| Saída de placa inexistente | Informar que não está estacionado |
| Entrada vazia | Solicitar placa válida |
| Opção inválida | Informar erro e continuar |

## 10. Limitações do sistema

O sistema foi desenvolvido para funcionar durante uma única sessão de execução.

As informações dos veículos e das movimentações são armazenadas temporariamente em memória. Ao encerrar o programa, os registros são perdidos.

## 11. Equipe de desenvolvimento

- **Jenifer Gonçalves da Silva** – Scrum Master e organização da equipe.
- **Roberta Flaviane Soares Paixão** – Desenvolvimento e documentação.
- **Patrick Ryan de Oliveira** – Interface e prototipação no Figma.

O papel de Scrum Master foi alternado entre os integrantes durante o desenvolvimento.

## 12. Professor responsável

Prof. Evandro José de Oliveira Júnior.

## 13. Disciplina

Desenvolvimento de Software 1.

**Faculdade de Engenharia de Software com Ênfase em Design e Arquitetura.**

## 14. Considerações finais

O ParkFlow tem como finalidade demonstrar a aplicação dos conceitos de desenvolvimento de software na criação de um sistema simples de gerenciamento de estacionamento.

Por meio do projeto, foram trabalhados conceitos de programação em Python, organização de tarefas, metodologia Scrum, controle de versão com Git e documentação de software.
