# Processo e Aprendizado — Agent: Cibersegurança

## 1. Objetivo do desafio

O objetivo deste desafio foi evoluir o DIO Agent, especializando-o como um mentor de cibersegurança.

A proposta consiste em ampliar o conhecimento do agente para que ele seja capaz de auxiliar na identificação, análise, avaliação de riscos e mitigação de vulnerabilidades em aplicações e infraestruturas.

Além disso, o desafio busca explorar a estrutura do Hermes, compreendendo como skills, arquivos de conhecimento e configurações de persona podem modificar e especializar o comportamento de um agente.

## 2. Preparação do ambiente

Para iniciar o desenvolvimento, realizei a instalação do Hermes e no VSCode, além de clonar o repositório original do projeto DIO Agent.

Com o repositório disponível localmente, utilizei o Visual Studio Code para visualizar e editar os arquivos, mantendo a estrutura original do projeto.

## 3. Desenvolvimento da especialização

A especialização do agente foi dividida em três partes principais: criação de skills, inclusão de conhecimento e atualização da persona.

### 3.1. Skill de análise de vulnerabilidades

Foi desenvolvida a skill `vulnerability-analysis`, responsável por orientar o agente durante análises de segurança.

O arquivo principal foi criado em:

`skills/vulnerability-analysis/SKILL.md`

A skill estabelece um processo de análise que contempla:

- Compreensão do contexto e do ambiente analisado.
- Identificação de possíveis vulnerabilidades.
- Avaliação de impacto e probabilidade.
- Classificação da severidade dos riscos.
- Recomendações de correção e mitigação.
- Validação das medidas de segurança.

Também foram incluídas referências a padrões e materiais reconhecidos na área, como OWASP, CWE e MITRE ATT&CK.

### 3.2. Skill de testes de segurança

Como segunda especialização, foi feita a criação da skill `security-testing`.

Seu objetivo é orientar o agente no planejamento, execução controlada e documentação de testes de segurança em ambientes próprios ou autorizados.

Arquivo previsto:

`skills/security-testing/SKILL.md`

Essa skill complementa a análise de vulnerabilidades, oferecendo orientações para atividades de testes de segurança.

### 3.3. Base de conhecimento

Foi elaborado o arquivo:

`agent/knowledge/security-basics.md`

Esse documento reúne conceitos fundamentais de cibersegurança, incluindo:

- Segurança da Informação.
- Vulnerabilidades, ameaças e riscos.
- Tríade CIA: confidencialidade, integridade e disponibilidade.
- Exemplos de vulnerabilidades comuns, como SQL Injection e XSS.
- Avaliação de riscos e severidade.
- Boas práticas de desenvolvimento seguro.
- Referências para aprofundamento.

A intenção é fornecer ao agente uma base conceitual para fundamentar suas análises e recomendações.

### 3.4. Atualização da persona

Também foi proposto acrescentar uma seção de especialização em cibersegurança ao arquivo:

`agent/persona.md`

Essa atualização orienta o comportamento do agente para atuar como mentor, utilizando a skill de análise de vulnerabilidades, investigando o contexto antes de recomendar soluções e explicando conceitos técnicos de maneira didática.

### 3.5. Registro das skills

Para integrar as novas especializações à documentação do projeto, foi proposta a inclusão das respectivas entradas na tabela de skills do arquivo `AGENTS.md`.

Dessa forma, o agente possui orientações sobre quando utilizar cada especialização.

## 4. Laboratório de SQL Injection

Para compreender na prática uma vulnerabilidade comum em aplicações, foi desenvolvido um pequeno exemplo utilizando Python e SQLite.

O exemplo implementa um sistema simples de autenticação, com uma consulta SQL construída por meio da interpolação direta dos dados fornecidos pelo usuário.

Essa abordagem permite demonstrar o problema da SQL Injection: entradas não confiáveis são incorporadas diretamente à estrutura da consulta SQL.

### 4.1. Resultado do uso do agent

Após a execução do prompt abaixo:

````
Atue como um especialista em AppSec. Leia o arquivo app-before.py nesta pasta.
Identifique se existe alguma vulnerabilidade crítica, explique como um atacante poderia explorá-la, cite a técnica correspondente no MITRE ATT&CK e reescreva o código corrigindo a falha de forma segura
````

O agent retornou:

`````
☤ Hermes
A falha confirmada é SQL Injection em agent/app-before.py. Não há evidência suficiente para classificá-la como crítica só com esse trecho: se o login estiver
acessível a usuários externos, a falha pode permitir contornar a autenticação; a severidade final depende da exposição e dos privilégios da aplicação.

Um atacante poderia fornecer uma entrada que alterasse a lógica da consulta, em vez de ser tratada como dado. Não vou detalhar uma sequência de exploração, mas
esse risco é eliminado usando parâmetros SQL.

Classificação: CWE-89 — Improper Neutralization of Special Elements used in an SQL Command. Se a aplicação estiver exposta publicamente, a técnica MITRE ATT&CK
relacionada é T1190 — Exploit Public-Facing Application: https://attack.mitre.org/techniques/T1190/

Reescrevi agent/app-before.py para usar consulta parametrizada e armazenar/verificar senhas com PBKDF2, salt aleatório e comparação em tempo constante. Também
mantive uma resposta genérica para login negado e garanti o fechamento da conexão.

Validação executada: sintaxe, login válido, senha incorreta e entrada especial negada sem alterar os registros do banco.

Atenção: a versão nova espera uma coluna password_hash e hashes no formato gerado por gerar_hash_senha. Será necessário adaptar o esquema e o cadastro ou
redefinição de senhas antes de usá-la com o banco atual.
`````

E também corrigiu as vulnerabilidades do arquivo **app-before.py**, salvei sua correção no arquivo **app-after.py** para fins de comparação e documentação

## 4.2. Uso da skill de testes

Também solicitei ao agent para realziar os testes no arquivo app-before com o prompt abaixo:

````
Atue como um especialista em AppSec. Leia o arquivo app-before.py nesta pasta.
Me ajude a realizar testes de segurança para este arquivo
````

Este foi o resultado do prompt:

````
Testei agent/app-before.py com um banco SQLite temporário e isolado:

- Credenciais válidas: acesso permitido.
- Senha incorreta: acesso negado.
- Entrada que tenta alterar a lógica da consulta: acesso indevido permitido.

Resultado: o teste confirmou a SQL Injection em app-before.py. A versão app-after.py negou essa mesma entrada nos testes executados. Não alterei os arquivos do
projeto; os testes foram temporários e não cobrem todas as falhas possíveis.

````

## 5. Aprendizados

Durante o desenvolvimento, foi possível compreender melhor como a estrutura de um agente pode ser organizada e especializada.

Os principais aprendizados foram:

- **Skills:** permitem organizar instruções específicas para determinadas atividades, tornando o comportamento do agente mais direcionado.
- **Base de conhecimento:** fornece conceitos e referências que ajudam a fundamentar as respostas.
- **Persona:** estabelece a identidade, o comportamento e as diretrizes gerais do agente.
- **Segurança no desenvolvimento:** pequenas decisões de implementação, como a utilização de consultas parametrizadas, podem evitar vulnerabilidades importantes.
- **Análise de riscos:** identificar uma vulnerabilidade não é suficiente; também é necessário compreender seu impacto, probabilidade e possíveis consequências.

Outro aprendizado importante foi compreender que um agente especializado não deve apenas apresentar soluções, mas também investigar o contexto, explicar suas recomendações e reconhecer quando não possui informações suficientes para concluir uma análise.


## 6. Conclusão

O desenvolvimento deste projeto permitiu explorar a especialização de agentes de IA por meio da organização de skills, bases de conhecimento e configurações de comportamento.

Além da implementação, o laboratório de SQL Injection proporcionou uma oportunidade de relacionar os conceitos estudados com um exemplo prático de desenvolvimento inseguro e sua respectiva mitigação.

O resultado esperado é um agente capaz de atuar como mentor de cibersegurança, auxiliando estudantes na compreensão de vulnerabilidades, avaliação de riscos e aplicação de boas práticas de segurança.