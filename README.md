# Presença+ — Sistema de Monitoramento Preventivo da Frequência Escolar

## 1. Sobre o projeto:

O **Presença+** é uma aplicação web acadêmica desenvolvida com o objetivo de realizar o monitoramento preventivo da frequência escolar dos estudantes, permitindo identificar situações de baixa frequência e facilitar o acompanhamento por meio de alertas e registros de intervenções.

O sistema apresenta indicadores em um dashboard, disponibiliza uma listagem geral de estudantes, organiza os casos que necessitam de atenção em uma central de alertas e permite registrar intervenções para acompanhamento.

O projeto foi desenvolvido como um MVP (Produto Mínimo Viável), utilizando dados fictícios para demonstração das funcionalidades.

**Importante!:** o sistema possui finalidade exclusivamente demonstrativa e acadêmica. Não deve ser utilizado para decisões reais sobre estudantes.

## 2. Problema que o sistema pretende solucionar:

A ausência de acompanhamento sistemático da frequência escolar pode dificultar a identificação antecipada de estudantes que apresentam um número elevado de faltas.

Quando essas informações não estão organizadas, torna-se mais difícil identificar situações que necessitam de atenção e registrar as ações realizadas pela instituição.

O Presença+ busca solucionar esse problema por meio da centralização das informações de frequência, identificação de situações que exigem acompanhamento e registro de intervenções.

## 3. Objetivos do projeto:

### Objetivo geral:

Desenvolver uma aplicação web para monitoramento preventivo da frequência escolar, facilitando a identificação de estudantes que necessitam de acompanhamento.

### Objetivos específicos:

- Centralizar as informações de frequência dos estudantes.
- Apresentar indicadores gerais por meio de um dashboard.
- Identificar estudantes com frequência que exige atenção.
- Disponibilizar uma central específica para visualização de alertas.
- Permitir o registro e acompanhamento de intervenções.
- Armazenar os registros de maneira persistente em banco de dados.
- Disponibilizar recursos de consulta e exportação de informações.

## 4. Principais funcionalidades implementadas:

### 4.1 Dashboard:

- Apresentação de indicadores gerais de frequência.
- Visualização demonstrativa da situação dos estudantes.
- Organização das informações para facilitar o acompanhamento.

### 4.2 Gestão de estudantes:

- Listagem geral dos estudantes cadastrados.
- Pesquisa por estudantes.
- Filtros para facilitar a localização dos registros.
- Visualização das informações de frequência e situação de cada estudante.

### 4.3 Central de alertas:

- Área separada para estudantes que apresentam situação diferente de Regular.
- Identificação de situações classificadas como Crítico ou Atenção.
- Aplicação de regras demonstrativas para classificação da frequência.

### 4.4 Registro de intervenções:

- Registro de intervenções relacionadas aos estudantes.
- Validação das informações enviadas.
- Registro do tipo de intervenção e observações.
- Persistência das intervenções no banco de dados.
- Atualização do status para acompanhamento quando uma intervenção é registrada em um caso crítico.

### 4.5 Exportação de dados:

- Exportação da listagem de estudantes em formato CSV.

### 4.6 Área gamificada do estudante:

- Interface demonstrativa voltada ao estudante.
- Apresentação de elementos de gamificação.
- Demonstração de pontos e acompanhamento individual.

### 4.7 API e monitoramento:

- API HTTP para comunicação entre front-end e back-end.
- Endpoint de verificação de saúde da aplicação.
- Validação dos dados recebidos.
- Respostas estruturadas em JSON.

## 5. Funcionalidades pendentes de implementação:

As funcionalidades abaixo não fazem parte da versão atual do MVP e representam possibilidades de evolução do projeto:

- Sistema de autenticação e controle de acesso por perfil.
- Cadastro, edição e gerenciamento completo de estudantes.
- Integração com sistemas oficiais de gestão escolar.
- Sincronização automática com dados reais de frequência.
- Notificações automáticas para responsáveis e equipe escolar.
- Histórico completo e auditoria das intervenções.
- Implementação de backups automatizados.
- Publicação da aplicação em ambiente de produção.
- Implementação de controles de segurança e privacidade adequados ao tratamento de dados de estudantes.

## 6. Tecnologias, frameworks e bibliotecas utilizadas:

| Tecnologia | Aplicação no projeto |
|---|---|
| Python 3 | Linguagem utilizada no back-end |
| HTML5 | Estrutura das páginas |
| CSS3 | Estilização e responsividade |
| JavaScript | Interatividade e comunicação com a API |
| SQLite | Banco de dados relacional |
| HTTP Server (biblioteca padrão Python) | Servidor HTTP e API REST |
| Fetch API | Comunicação entre front-end e back-end |
| JSON | Formato de comunicação dos dados |
| CSV | Exportação dos registros |
| Unittest | Testes automatizados |

O projeto utiliza recursos nativos do Python e do navegador, não dependendo de frameworks externos ou bibliotecas de terceiros para sua execução.

## 7. Arquitetura da solução:

O Presença+ utiliza uma arquitetura cliente-servidor, dividida em três componentes principais:

**Front-end:**
Responsável pela interface visual e interação com os usuários. Desenvolvido utilizando HTML, CSS e JavaScript.

**Back-end:**
Responsável pelo processamento das requisições HTTP, validação das informações, aplicação das regras de negócio e comunicação com o banco de dados. Desenvolvido em Python.

**Banco de dados:**
Responsável pelo armazenamento persistente dos registros de estudantes e intervenções, utilizando SQLite.

### Fluxo de funcionamento:

1. O usuário acessa a aplicação pelo navegador.
2. O JavaScript realiza requisições utilizando Fetch API.
3. O servidor Python recebe as requisições nos endpoints da API.
4. O back-end valida as informações recebidas.
5. Os dados são consultados ou armazenados no SQLite.
6. O servidor retorna uma resposta em JSON.
7. O front-end atualiza as informações apresentadas na interface.

### Principais endpoints da API:

| Método | Endpoint | Descrição |
|---|---|---|
| GET | `/api/health` | Verifica a disponibilidade da API |
| GET | `/api/students` | Consulta os estudantes |
| GET | `/api/interventions` | Consulta as intervenções |
| POST | `/api/interventions` | Registra uma intervenção |
| POST | `/api/students/{id}/follow-up` | Atualiza o acompanhamento do estudante |

## 8. Estrutura de diretórios:

```text
presenca-plus/
│
├── index.html
├── styles.css
├── app.js
├── server.py
├── presenca_plus.db
├── README.md
│
└── tests/
    └── test_api.py
```

**Descrição dos arquivos:**

- `index.html`: estrutura da interface da aplicação.
- `styles.css`: estilos e responsividade.
- `app.js`: funcionalidades do front-end e comunicação com a API.
- `server.py`: servidor HTTP, endpoints e acesso ao banco de dados.
- `presenca_plus.db`: banco de dados SQLite, criado automaticamente.
- `tests/test_api.py`: testes automatizados básicos da API.
- `README.md`: documentação do projeto.

## 9. Pré-requisitos para execução:

Para executar o projeto, são necessários:

- Python versão 3.10 ou superior.
- Navegador atualizado (Google Chrome, Microsoft Edge ou Firefox).
- Sistema operacional Windows, Linux ou macOS.
- Terminal ou prompt de comando.

Não é necessário instalar o pip ou bibliotecas externas, pois o projeto utiliza exclusivamente a biblioteca padrão do Python.

## 10. Instalação, configuração e execução:

### 10.1 Obter o projeto:

Baixe ou clone o repositório:

```bash
git clone https://github.com/ggui0/presenca-plus/
```

Entre na pasta do projeto:

```bash
cd presenca-plus
```

Caso tenha recebido o projeto em arquivo ZIP, extraia o conteúdo e abra a pasta `presenca-plus` no terminal.

### 10.2 Executar a aplicação:

No Windows:

```bash
py server.py
```

Ou:

```bash
python server.py
```

No Linux ou macOS:

```bash
python3 server.py
```

### 10.3 Acessar a aplicação:

Após iniciar o servidor, abra o navegador e acesse:

```text
http://127.0.0.1:8000
```

### 10.4 Encerrar a aplicação:

Para encerrar o servidor, volte ao terminal e pressione:

```text
Ctrl + C
```

## 11. Configuração de variáveis de ambiente:

A versão atual do Presença+ não exige variáveis de ambiente para sua execução.

As configurações necessárias para iniciar a aplicação estão definidas no próprio projeto.

## 12. Banco de dados e persistência:

O projeto utiliza SQLite para armazenar os registros da aplicação.

O banco de dados é criado automaticamente no primeiro início do servidor, por meio do arquivo:

```text
presenca_plus.db
```

Os registros permanecem armazenados mesmo após o encerramento e a reinicialização da aplicação.

Para reiniciar a base de demonstração, encerre o servidor e remova o arquivo `presenca_plus.db`. Um novo banco será criado na próxima execução.

## 13. Testes automatizados:

O projeto possui testes automatizados básicos utilizando a biblioteca `unittest` do Python.

Para executar os testes, mantenha o servidor em execução e abra outro terminal na pasta do projeto.

Execute:

```bash
python -m unittest discover -s tests -v
```

Os testes verificam:

- Disponibilidade da API.
- Consulta dos estudantes.
- Persistência de uma intervenção.
- Rejeição de informações inválidas.

### Resultados dos testes:

Os testes automatizados básicos da API foram executados com sucesso.

- Total de testes: 4
- Testes aprovados: 4
- Testes com falha: 0
- Tempo de execução: 0,126 segundos.

Os testes verificaram a disponibilidade da API, consulta de estudantes,
persistência de intervenções e rejeição de informações inválidas.

## 14. Regras de negócio e validações:

O sistema implementa as seguintes validações:

- Frequência limitada entre 0 e 100.
- Quantidade de faltas não negativa.
- Status restrito às categorias Crítico, Atenção e Regular.
- Intervenções vinculadas a estudantes existentes.
- Tipos de intervenção limitados aos valores permitidos.
- Observações limitadas a 1000 caracteres.
- Validação dos dados recebidos pela API.
- Utilização de códigos HTTP para indicar o resultado das requisições.

As classificações de frequência são demonstrativas e não representam um modelo preditivo validado.

## 15. Segurança, privacidade e limitações:

O Presença+ é um MVP acadêmico e utiliza exclusivamente dados fictícios.

A versão atual não implementa autenticação, controle de acesso por perfil, HTTPS, proteção CSRF, auditoria completa, backups automatizados ou controles operacionais necessários para utilização em ambiente real.

Por envolver uma proposta relacionada a estudantes, uma futura implantação deverá considerar os requisitos da LGPD, incluindo finalidade do tratamento, base legal, controle de acesso, segurança, retenção e proteção dos dados pessoais.

Os alertas possuem caráter preventivo e demonstrativo. Não devem ser utilizados isoladamente para classificar, punir ou tomar decisões sobre estudantes.

## 16. Equipe de desenvolvimento e contribuições:

Preencher com os dados reais de todos os integrantes do grupo.

| Nome completo | Matrícula | Principais contribuições |
|---|---|---|
| Guilherme Pietro Luna Diniz | 01576841 | Desenvolvimento da interface do dashboard, organização dos indicadores de frequência escolar e visualização dos dados estatísticos. |
| Jenyffer Mery Gomes Andrade | 01599642 | Desenvolvimento da interface de alunos e frequência, implementação da listagem de estudantes, filtros e indicadores de presença. |
| Luiz Vinicius Lima da Silva | 01603161 | Desenvolvimento do módulo de alertas preventivos, implementação das regras de identificação de alunos em risco e funcionalidades de acompanhamento escolar. |
| Ronaldo de Souza Paixão Júnior | 01604034 | Desenvolvimento do back-end, criação da API para comunicação com o front-end, implementação das regras de negócio e integração com o banco de dados. |
| Rosilene da Silva Lima | 01619051 | Desenvolvimento da área gamificada do aluno, implementação de pontos, conquistas e indicadores de progresso, além da contribuição para a documentação e os testes do sistema. |

Cada integrante deve ter suas contribuições descritas de maneira objetiva, identificando as funcionalidades, arquivos ou atividades pelas quais foi responsável.

## 17. Links do projeto:

- **Repositório GitHub:** https://github.com/ggui0/presenca-plus
- **Projeto no CORETO:** https://coreto.app.emprel.gov.br/banco-de-bo/monitoramento-da-evasao-escolar-em-tempo-real
- **Vídeo demonstrativo:** Enviado via teams
- **Sistema publicado (Deploy):** Não realizado nesta versão.

Caso o sistema seja publicado posteriormente, substituir a informação acima pelo endereço de acesso.

## 18. Considerações finais:

O Presença+ apresenta uma solução inicial para o monitoramento preventivo da frequência escolar, demonstrando como a organização dos dados, a utilização de indicadores e o registro de intervenções podem contribuir para o acompanhamento dos estudantes.

A aplicação foi desenvolvida como MVP, contemplando interface web, API HTTP, persistência em banco de dados e testes automatizados básicos.

O projeto poderá receber novas funcionalidades e melhorias de segurança, autenticação e integração em versões futuras, para fins de aprimoramento da aplicação.
