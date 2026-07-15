# TaskFlow

Sistema web de gerenciamento de tarefas desenvolvido para a disciplina de Engenharia de Software, aplicando conceitos de versionamento com Git e GitHub, organização incremental do projeto, testes automatizados e integração contínua.

## Objetivo

O objetivo do projeto é permitir o cadastro, acompanhamento e controle de tarefas de forma simples, oferecendo uma aplicação funcional que demonstre a aplicação prática de conceitos de Engenharia de Software e metodologias ágeis.

## Escopo do Projeto

O sistema TaskFlow foi desenvolvido para permitir o gerenciamento básico de tarefas, incluindo:

- Cadastro de tarefas
- Listagem de tarefas
- Edição de tarefas
- Exclusão de tarefas
- Alteração de status entre pendente e concluída

## Metodologia Utilizada

O projeto foi desenvolvido de forma incremental, com evolução em etapas registradas por commits descritivos no Git. A organização das atividades segue a proposta de metodologia ágil apresentada no trabalho, com divisão em pequenas entregas, rastreabilidade das mudanças e uso de versionamento contínuo.

## Tecnologias Utilizadas

- Python
- Flask
- SQLite
- Flask-SQLAlchemy
- Pytest
- Git
- GitHub Actions

## Estrutura do Projeto

```bash
taskflow/
├── src/
│   ├── app.py
│   ├── models.py
│   └── templates/
│       ├── index.html
│       └── edit.html
├── tests/
│   └── test_app.py
├── .github/
│   └── workflows/
│       └── ci.yml
├── requirements.txt
├── README.md
└── venv/
```

## Como Executar o Projeto

1. Clone o repositório:
```bash
git clone <URL_DO_REPOSITORIO>
cd taskflow
```

2. Ative o ambiente virtual:
```bash
source venv/bin/activate
```

3. Instale as dependências:
```bash
pip install -r requirements.txt
```

4. Execute a aplicação:
```bash
python src/app.py
```

5. Acesse no navegador:
```bash
http://127.0.0.1:5000
```

## Como Executar os Testes

Com o ambiente virtual ativo, execute:

```bash
pytest
```

## Integração Contínua

O projeto possui um pipeline básico configurado com GitHub Actions para executar os testes automatizados a cada `push` e `pull request` na branch `main`.

## Histórico de Desenvolvimento

O desenvolvimento foi registrado com commits descritivos, permitindo acompanhar a evolução da aplicação desde a estrutura inicial até a implementação do CRUD, testes automatizados e integração contínua.

## Autor

Projeto desenvolvido por Erick Fábio para fins acadêmicos na disciplina de Software Enginnering I.