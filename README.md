<h1 align="center">
<picture>
<source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/cabecalho-cel-escuro.svg">
<source media="(max-width: 600px)" srcset="assets/cabecalho-cel.svg">
<source media="(prefers-color-scheme: dark)" srcset="assets/cabecalho-escuro.svg">
<img src="assets/cabecalho.svg" width="100%" alt="Matheus Bitencourt, Software Engineer | QA & Test Automation. Java, TypeScript e Playwright. Bauru, SP, Brasil. Projetos: Mosaico, bolsa brasileira; Rumo ao Júnior, estudo para devs; Orbis, economia global; Curva, Tesouro Direto; Fluxo, finanças pessoais.">
</picture>
</h1>

<p align="center">Sou desenvolvedor de software com foco em qualidade e automação de testes. Crio produtos web em Java e TypeScript, da ideia à publicação.</p>

<p align="center">Quatro dos cinco projetos abaixo tratam de finanças, área em que cada número precisa estar certo. Por isso, automatizo a conferência de cálculos, APIs e telas.</p>

<p align="center">No estágio na MSTech, ampliei a integração contínua (CI) no GitHub Actions para executar mais testes automaticamente e entreguei uma funcionalidade de ponta a ponta.</p>

<p align="center"><a href="https://www.linkedin.com/in/matheus-bitencourt-5b2015445/"><img src="assets/linkedin.svg" height="32" alt="LinkedIn de Matheus Bitencourt"></a></p>

<hr>

<h2 align="center">Projetos no ar</h2>

<p align="center">Idealizei, desenvolvi, testei e publiquei estes cinco produtos. Em cada um, mostro uma decisão de engenharia e como testei. Todos abrem direto no navegador.</p>

<table align="center">
<tr><td align="center" width="100%">
<h3 align="center">Mosaico</h3>
<p align="center">A bolsa brasileira (B3) em uma tela: mais de 1.500 ações, FIIs, ETFs e BDRs, com tamanho pelo valor negociado e cor pela variação do dia.</p>
</td></tr>
<tr><td align="center" width="100%">
<a href="https://th3usbit.github.io/mosaico/"><img src="https://raw.githubusercontent.com/Th3usBit/mosaico/main/docs/capa.jpg" width="520" alt="Tela do Mosaico: mapa da B3 com um bloco por ativo, resumo do dia e detalhe de uma empresa"></a>
</td></tr>
<tr><td align="center" width="100%">
<p align="center"><sub>Java 21 · Spring Boot · TypeScript · React</sub></p>
<p align="center">Optei por um site estático, que dispensa servidor. Um programa em Java reúne cinco fontes públicas e gera os arquivos. Se uma coleta é interrompida, o último mapa válido continua no ar.</p>
<p align="center"><b>401 testes no CI</b>, em JUnit 5, Vitest e Playwright. Neles, comparo os números da tela com os dados de origem.</p>
<p align="center"><a href="https://th3usbit.github.io/mosaico/"><img src="assets/ver-ao-vivo.svg" height="28" alt="Ver o Mosaico ao vivo"></a> <a href="https://github.com/Th3usBit/mosaico"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/codigo-escuro.svg"><img src="assets/codigo.svg" height="28" alt="Código do Mosaico"></picture></a> <a href="https://github.com/Th3usBit/mosaico/actions/workflows/ci.yml"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/testes-escuro.svg"><img src="assets/testes.svg" height="28" alt="Testes do Mosaico"></picture></a></p>
</td></tr>
</table>

<table align="center">
<tr><td align="center" width="100%">
<h3 align="center">Rumo ao Júnior</h3>
<p align="center">Plano de 42 dias para a prova técnica de desenvolvedor, com flashcards, questões e simulados.</p>
</td></tr>
<tr><td align="center" width="100%">
<a href="https://th3usbit.github.io/rumo-ao-junior/?demo"><img src="https://raw.githubusercontent.com/Th3usBit/Th3usBit/main/assets/capa-rumo.jpg" width="520" alt="Tela do Rumo ao Júnior: painel de estudo com progresso, revisões e próxima tarefa"></a>
</td></tr>
<tr><td align="center" width="100%">
<p align="center"><sub>JavaScript · HTML · CSS · Playwright</sub></p>
<p align="center">Implementei como função pura o SM-2, algoritmo de repetição espaçada que agenda os 241 flashcards conforme cada resposta.</p>
<p align="center"><b>160 testes de ponta a ponta (E2E)</b> em Playwright, 48 deles de acessibilidade. Simulo o relógio para conferir os 25 minutos do pomodoro.</p>
<p align="center"><a href="https://th3usbit.github.io/rumo-ao-junior/?demo"><img src="assets/ver-ao-vivo.svg" height="28" alt="Ver o Rumo ao Júnior ao vivo"></a> <a href="https://github.com/Th3usBit/rumo-ao-junior"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/codigo-escuro.svg"><img src="assets/codigo.svg" height="28" alt="Código do Rumo ao Júnior"></picture></a> <a href="https://github.com/Th3usBit/rumo-ao-junior/tree/main/testes/e2e"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/testes-escuro.svg"><img src="assets/testes.svg" height="28" alt="Testes do Rumo ao Júnior"></picture></a></p>
</td></tr>
</table>

<table align="center">
<tr><td align="center" width="100%">
<h3 align="center">Orbis</h3>
<p align="center">O calendário econômico de mais de 80 países em um globo 3D.</p>
</td></tr>
<tr><td align="center" width="100%">
<a href="https://th3usbit.github.io/orbis/"><img src="https://raw.githubusercontent.com/Th3usBit/orbis/main/.github/assets/capa.jpg" width="520" alt="Tela do Orbis: globo 3D com os eventos econômicos marcados em cada país"></a>
</td></tr>
<tr><td align="center" width="100%">
<p align="center"><sub>JavaScript · three.js · WebGL · Python</sub></p>
<p align="center">Cada fonte dá um nome e um horário ao mesmo evento. Para unir os registros, escrevi um coletor em Python que compara país, horário, período e título.</p>
<p align="center"><b>410 verificações no CI</b>: testo regras e dados em Linux, Windows e macOS, e a interface em Chromium e WebKit.</p>
<p align="center"><a href="https://th3usbit.github.io/orbis/"><img src="assets/ver-ao-vivo.svg" height="28" alt="Ver o Orbis ao vivo"></a> <a href="https://github.com/Th3usBit/orbis"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/codigo-escuro.svg"><img src="assets/codigo.svg" height="28" alt="Código do Orbis"></picture></a> <a href="https://github.com/Th3usBit/orbis/actions/workflows/ci.yml"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/testes-escuro.svg"><img src="assets/testes.svg" height="28" alt="Testes do Orbis"></picture></a></p>
</td></tr>
</table>

<table align="center">
<tr><td align="center" width="100%">
<h3 align="center">Curva</h3>
<p align="center">Taxas, preços e simulador de venda do Tesouro Direto, com dados oficiais.</p>
</td></tr>
<tr><td align="center" width="100%">
<a href="https://th3usbit.github.io/curva/"><img src="https://raw.githubusercontent.com/Th3usBit/curva/main/docs/capa.jpg" width="520" alt="Tela da Curva: taxas do Tesouro Prefixado por vencimento em um gráfico"></a>
</td></tr>
<tr><td align="center" width="100%">
<p align="center"><sub>Python · JavaScript · GitHub Actions</sub></p>
<p align="center">Escrevi o motor que calcula o preço de 8 tipos de título. A publicação depende dele: os dados vão ao ar quando a conta do dia fecha com os preços oficiais.</p>
<p align="center"><b>66 testes antes de cada publicação</b>. Nos prefixados, o cálculo fecha ao centavo com o preço oficial.</p>
<p align="center"><a href="https://th3usbit.github.io/curva/"><img src="assets/ver-ao-vivo.svg" height="28" alt="Ver a Curva ao vivo"></a> <a href="https://github.com/Th3usBit/curva"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/codigo-escuro.svg"><img src="assets/codigo.svg" height="28" alt="Código da Curva"></picture></a> <a href="https://github.com/Th3usBit/curva/actions/workflows/pages.yml"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/testes-escuro.svg"><img src="assets/testes.svg" height="28" alt="Testes da Curva"></picture></a></p>
</td></tr>
</table>

<table align="center">
<tr><td align="center" width="100%">
<h3 align="center">Fluxo</h3>
<p align="center">Receitas, despesas e saldo em um painel que mostra para onde vai o dinheiro.</p>
</td></tr>
<tr><td align="center" width="100%">
<a href="https://th3usbit.github.io/fluxo-controle-financeiro/"><img src="https://raw.githubusercontent.com/Th3usBit/fluxo-controle-financeiro/main/.github/assets/capa.jpg" width="520" alt="Tela do Fluxo: receitas, despesas, saldo e gastos por categoria"></a>
</td></tr>
<tr><td align="center" width="100%">
<p align="center"><sub>TypeScript · Next.js · Express · SQLite</sub></p>
<p align="center">Separei a interface da origem dos dados com um contrato único. Assim, a mesma tela funciona com a API em Express ou direto no navegador.</p>
<p align="center"><b>37 testes no CI</b>: 18 na API, com Supertest, e 19 na interface, com Testing Library.</p>
<p align="center"><a href="https://th3usbit.github.io/fluxo-controle-financeiro/"><img src="assets/ver-ao-vivo.svg" height="28" alt="Ver o Fluxo ao vivo"></a> <a href="https://github.com/Th3usBit/fluxo-controle-financeiro"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/codigo-escuro.svg"><img src="assets/codigo.svg" height="28" alt="Código do Fluxo"></picture></a> <a href="https://github.com/Th3usBit/fluxo-controle-financeiro/actions/workflows/ci.yml"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/testes-escuro.svg"><img src="assets/testes.svg" height="28" alt="Testes do Fluxo"></picture></a></p>
</td></tr>
</table>

<table align="center">
<tr><td align="center" width="100%">
<h3 align="center">Em desenvolvimento: trading quantitativo</h3>
</td></tr>
<tr><td align="center" width="100%">
<p align="center">Construo um sistema de trading quantitativo com 3 microsserviços orientados a eventos, em Java 21, C++ e Rust. Uso Spring Boot, Kafka e PostgreSQL, e o sistema opera em simulação com preços reais. O repositório é privado, e apresento o código sob demanda.</p>
</td></tr>
</table>

<hr>

<h2 align="center">Como testo</h2>

<p align="center">Escolho o tipo de teste pelo que preciso proteger. Cada linha leva ao código do teste, aberto no GitHub.</p>

<table align="center">
<tr><th align="center" width="30%">O que protejo</th><th align="center" width="70%">Como confiro</th></tr>
<tr><td align="center"><b>Regras e cálculos</b></td><td align="center">Comparo o resultado com valores esperados, limites e entradas inválidas em testes unitários<br><a href="https://github.com/Th3usBit/mosaico/tree/main/tests">Mosaico: JUnit 5 e Vitest</a></td></tr>
<tr><td align="center"><b>Contrato da API</b></td><td align="center">Confiro códigos de resposta, validação, filtros e totais<br><a href="https://github.com/Th3usBit/fluxo-controle-financeiro/tree/main/server/tests">Fluxo: testes da API</a></td></tr>
<tr><td align="center"><b>Jornada de quem usa</b></td><td align="center">Percorro o caminho completo em Playwright, do primeiro clique ao resultado<br><a href="https://github.com/Th3usBit/mosaico/blob/main/tests/e2e/journey.spec.ts">Mosaico: jornada do usuário</a></td></tr>
<tr><td align="center"><b>Acesso para todas as pessoas</b></td><td align="center">Verifico com axe-core as regras da WCAG, padrão internacional de acessibilidade, e testo teclado e foco<br><a href="https://github.com/Th3usBit/rumo-ao-junior/blob/main/testes/e2e/acessibilidade.spec.ts">Rumo ao Júnior: acessibilidade</a></td></tr>
<tr><td align="center"><b>Números corretos</b></td><td align="center">Comparo a tela com a origem dos dados, e o cálculo com o preço oficial<br><a href="https://github.com/Th3usBit/mosaico/blob/main/tests/e2e/integrity.spec.ts">Mosaico: tela e dados</a> · <a href="https://github.com/Th3usBit/curva/blob/main/tests/test_dados_e_modelo.py">Curva: preços oficiais</a></td></tr>
<tr><td align="center"><b>Resposta a imprevistos</b></td><td align="center">Simulo arquivo inválido, erro de rede e perda do contexto gráfico (WebGL)<br><a href="https://github.com/Th3usBit/rumo-ao-junior/blob/main/testes/e2e/dados.spec.ts">Rumo ao Júnior: dados</a> · <a href="https://github.com/Th3usBit/orbis/blob/main/tests/ui.test.mjs">Orbis: interface</a></td></tr>
</table>

<hr>

<h2 align="center">Experiência e formação</h2>

<table align="center">
<tr><th align="center" width="30%">Onde</th><th align="center" width="70%">Atividades</th></tr>
<tr><td align="center"><b>MSTech Educação e Tecnologia</b><br>Estágio, de fevereiro a novembro de 2026</td><td align="center">Entreguei uma funcionalidade de ponta a ponta, com RabbitMQ, PostgreSQL e Angular.<br><br>Automatizei testes E2E e de regressão com Playwright, Cypress e Selenium.<br><br>Escrevi testes unitários e de integração com JUnit, de front-end com Jasmine e Karma e de API com Postman.<br><br>Trabalhei por pull request, com revisão de código e testes no CI.</td></tr>
<tr><td align="center"><b>UNISAGRADO</b></td><td align="center">Tecnologia em Análise e Desenvolvimento de Sistemas, em andamento</td></tr>
</table>

<hr>

<h2 align="center">Stack</h2>

<table align="center">
<tr><th align="center" width="30%">Área</th><th align="center" width="70%">O que uso</th></tr>
<tr><td align="center"><b>Testes</b></td><td align="center">Playwright · Cypress · Selenium · JUnit 5 · Mockito · Vitest · Supertest · Testing Library · pytest · Jasmine · Karma · Postman · axe-core</td></tr>
<tr><td align="center"><b>Linguagens</b></td><td align="center">Java · TypeScript · JavaScript · Python · SQL</td></tr>
<tr><td align="center"><b>Back-end</b></td><td align="center">Spring Boot · Node.js · Express · API REST · RabbitMQ · Kafka</td></tr>
<tr><td align="center"><b>Front-end</b></td><td align="center">React · Next.js · Angular · HTML · CSS · acessibilidade (WCAG)</td></tr>
<tr><td align="center"><b>Dados</b></td><td align="center">PostgreSQL · SQLite · Redis</td></tr>
<tr><td align="center"><b>DevOps</b></td><td align="center">GitHub Actions · Docker · Linux (Ubuntu e Debian) · Prometheus · Grafana</td></tr>
<tr><td align="center"><b>Métodos</b></td><td align="center">Kanban · Conventional Commits</td></tr>
<tr><td align="center"><b>IA</b></td><td align="center">Uso o Claude Code para gerar e revisar testes e código, e confiro o resultado com testes automatizados</td></tr>
</table>

<hr>

<h2 align="center">Atividade no GitHub</h2>

<p align="center">
<picture>
<source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/atividade-cel-escuro.svg">
<source media="(max-width: 600px)" srcset="assets/atividade-cel.svg">
<source media="(prefers-color-scheme: dark)" srcset="assets/atividade-escuro.svg">
<img src="assets/atividade.svg" width="100%" alt="Atividade pública no GitHub: contribuições no último ano, dias ativos, contribuições dos últimos 30 dias, contribuições por mês">
</picture>
</p>
