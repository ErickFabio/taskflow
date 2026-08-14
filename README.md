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


A metodologia adotada no projeto foi Kanban, com organização das tarefas no GitHub Projects nas colunas To Do, In Progress e Done. Isso permitiu acompanhar a evolução incremental do sistema e registrar o andamento das atividades ao longo do desenvolvimento.


## Gestão de Mudanças


Durante o desenvolvimento, foi simulada uma mudança de escopo com a adição de uma funcionalidade complementar ao sistema. Essa mudança foi registrada no README, refletida no quadro Kanban e acompanhada por commit específico no histórico do projeto.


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


Projeto desenvolvido por Erick Fábio para fins acadêmicos na disciplina de Engenharia de Software.

## Mudança de escopo

Durante o desenvolvimento do TaskFlow, foi identificada uma nova necessidade de negócio da startup de logística utilizada como contexto do projeto. Com o aumento da quantidade de tarefas, tornou-se necessário diferenciar as atividades mais urgentes das tarefas comuns, principalmente para facilitar a priorização das demandas operacionais.

Para atender a essa necessidade, o escopo do sistema foi ampliado com a inclusão do campo `prioridade` na entidade `Task`. Esse campo aceita os valores `Baixa`, `Média` e `Alta`. Quando o usuário não informa uma prioridade, o sistema utiliza `Média` como valor padrão.

A alteração foi aplicada nos seguintes pontos:

- modelo `Task`, com a inclusão do campo `prioridade`;
- formulário de cadastro;
- formulário de edição;
- listagem das tarefas;
- validação dos valores permitidos.

A regra implementada impede valores diferentes de `Baixa`, `Média` ou `Alta`. Caso um valor inválido ou nenhum valor seja enviado, a aplicação utiliza `Média`.

Essa mudança foi registrada na Issue `#10 - Mudança de escopo`, adicionada ao projeto `TaskFlow Kanban` e implementada pelo commit:

```text
feat: adiciona prioridade às tarefas
```

A alteração demonstra como uma necessidade real do negócio pode provocar uma mudança no escopo técnico e como o GitHub permite rastrear a relação entre requisito, Issue, card, código e commit.
