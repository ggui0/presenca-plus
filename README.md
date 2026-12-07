# Presença+ — MVP de monitoramento preventivo da frequência escolar

Aplicação web acadêmica com front-end, API HTTP e persistência local SQLite. Os nomes e números são **fictícios**; não utilizar para decisões reais sobre estudantes.

## Requisitos
- Python 3.10 ou superior (não requer `pip` nem bibliotecas externas).
- Navegador atualizado.

## Executar
1. Extraia a pasta do projeto.
2. Abra um terminal dentro da pasta `presenca-plus`.
3. Execute `python server.py` (Windows também pode usar `py server.py`).
4. Abra `http://127.0.0.1:8000` no navegador.
5. Para encerrar, volte ao terminal e pressione `Ctrl+C`.

O servidor cria automaticamente `presenca_plus.db` no primeiro início. Esse arquivo SQLite mantém os registros entre reinicializações. Para reiniciar os dados fictícios, encerre o servidor e apague `presenca_plus.db`; ele será recriado na próxima execução.

## Funcionalidades
- Dashboard com indicadores e visualização demonstrativa da frequência.
- Lista geral de alunos com pesquisa e filtros.
- Central de alertas separada, mostrando somente estudantes com status diferente de Regular.
- Regras transparentes e demonstrativas de classificação por frequência; o alerta indica necessidade de acolhimento, não confirma evasão.
- Registro de intervenções com validação de aluno, tipo e tamanho das observações.
- Persistência das intervenções em SQLite e atualização do status para acompanhamento quando uma intervenção é registrada em um caso crítico.
- Exportação CSV da lista de alunos.
- Área gamificada do aluno em modo de demonstração.
- API REST local e endpoint de verificação de saúde.

## Arquitetura e decisões técnicas
- **Front-end:** `index.html`, HTML semântico, CSS responsivo e JavaScript nativo; não depende de CDN ou bibliotecas externas.
- **Back-end:** `server.py`, servidor HTTP e API REST implementados com a biblioteca padrão do Python. Essa escolha mantém o MVP fácil de executar e auditar em ambiente acadêmico.
- **Persistência:** SQLite (`presenca_plus.db`), banco relacional em arquivo que não exige serviço separado.
- **Fluxo:** navegador → `fetch()` → endpoints `/api/...` → validação no servidor → SQLite → resposta JSON → atualização da interface.
- **Endpoints:** `GET /api/health`, `GET /api/students`, `GET /api/interventions`, `POST /api/interventions` e `POST /api/students/{id}/follow-up`.
- **Integridade:** chaves estrangeiras, restrições para frequência e status, validação do JSON, campos permitidos, tamanho máximo de observações e mensagens de erro HTTP.

## Estrutura
```
presenca-plus/
├── index.html              # estrutura da interface
├── styles.css              # estilos responsivos
├── app.js                  # interações e chamadas à API
├── server.py               # API HTTP e acesso ao SQLite
├── presenca_plus.db        # criado automaticamente ao executar
├── README.md               # documentação
└── tests/
    └── test_api.py         # testes automatizados básicos da API
```

## Testes
Com o servidor rodando, em outro terminal execute `python -m unittest discover -s tests -v`. Os testes usam a API local e verificam saúde, leitura dos alunos, persistência de uma intervenção e rejeição de entrada inválida.

## Regras de negócio e validações
- Frequência entre 0 e 100; faltas não negativas.
- Status restrito a `Crítico`, `Atenção` e `Regular`.
- Intervenção deve referenciar aluno existente e um tipo permitido.
- Observações são limitadas a 1000 caracteres.
- A API responde com códigos HTTP e mensagens de erro em JSON.
- Ao registrar intervenção em aluno crítico, a interface solicita atualização do caso para `Atenção`, que fica salva no SQLite.

## Segurança, privacidade e limitações
- Os dados incluídos são dados fictícios para demonstração.
- Este é um MVP local, não um sistema pronto para produção: ainda não implementa login, perfis e autorização, HTTPS, proteção CSRF, auditoria completa, backups, notificações externas, integração com sistemas oficiais ou controles operacionais para dados de menores.
- Não coloque dados reais de alunos nesta versão. Antes de qualquer piloto, a instituição deve aprovar o tratamento, definir finalidade, base legal, acesso mínimo, retenção, segurança, resposta a incidentes e medidas adequadas à LGPD.
- Os alertas são regras ilustrativas e não foram validados como modelo preditivo. Não devem ser usados isoladamente para classificar, punir ou tomar decisões sobre estudantes.
- A gamificação é demonstrativa; a conta individual e os pontos não são autenticados nem sincronizados com presença real.

## Roteiro sugerido para o vídeo demonstrativo
1. Apresentar o problema, os objetivos e os dois perfis de uso.
2. Navegar no dashboard, na lista geral de alunos e na central separada de alertas.
3. Registrar uma intervenção e mostrar que ela continua disponível após atualizar a página ou reiniciar o servidor.
4. Mostrar o CSV exportado e a área gamificada, esclarecendo que os dados são fictícios.
5. Mostrar `server.py`, os endpoints, as tabelas SQLite e a validação de uma entrada inválida.
6. Explicar as escolhas técnicas, limitações e melhorias necessárias antes de uso real.
7. Cada integrante deve explicar e demonstrar sua própria contribuição. Preencher abaixo antes da entrega.

## Equipe e contribuições — preencher antes da entrega
| Nome completo | Matrícula | Contribuições verificáveis |
|---|---|---|
| [Integrante 1] | [Matrícula] | [Arquivos/tarefas realizados] |
| [Integrante 2] | [Matrícula] | [Arquivos/tarefas realizados] |
| [Integrante 3] | [Matrícula] | [Arquivos/tarefas realizados] |

## Links para entrega — preencher após publicar
- Projeto no CORETO: [inserir link]
- Repositório GitHub: [inserir link]
- Vídeo demonstrativo: [inserir link]
- Deploy (se houver): [inserir link]
