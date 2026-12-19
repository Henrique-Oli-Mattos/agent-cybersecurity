# Fundamentos de Segurança da Informação

Este documento reúne conceitos fundamentais de segurança da informação para auxiliar na identificação, análise e mitigação de vulnerabilidades em aplicações e infraestruturas.

Seu objetivo é servir como referência para análises conduzidas pelo DIO Agent, oferecendo uma base conceitual para compreender ameaças, vulnerabilidades e riscos.

## 1. Conceitos fundamentais

### Segurança da Informação

Segurança da Informação é o conjunto de práticas, políticas e controles utilizados para proteger informações contra acessos, alterações, exposições ou indisponibilidades não autorizadas.

### Vulnerabilidade

Uma vulnerabilidade é uma fraqueza presente em um sistema, aplicação, infraestrutura ou processo que pode ser explorada e causar impactos à segurança.

Exemplos:
- Consultas SQL construídas por concatenação de entradas do usuário.
- Senhas armazenadas sem proteção adequada.
- Serviços expostos sem necessidade.
- Permissões excessivas em arquivos e sistemas.
- Bibliotecas desatualizadas com falhas conhecidas.

### Ameaça

Uma ameaça é uma situação, evento ou agente capaz de explorar uma vulnerabilidade e causar danos a um ativo.

Exemplos:
- Malware.
- Phishing.
- Ataques de força bruta.
- Exploração de falhas em aplicações.
- Acesso não autorizado.

### Risco

O risco representa a possibilidade de uma ameaça explorar uma vulnerabilidade e gerar consequências negativas para um sistema ou organização.

Sua avaliação deve considerar principalmente a probabilidade de ocorrência e o impacto potencial.

## 2. Tríade CIA

A tríade CIA é um dos principais fundamentos da Segurança da Informação. Ela representa três propriedades essenciais que devem ser protegidas.

### Confidencialidade (Confidentiality)

Garante que as informações sejam acessadas somente por pessoas ou sistemas autorizados.

Exemplos de controles:
- Controle de acesso.
- Autenticação.
- Criptografia.
- Gerenciamento de permissões.

### Integridade (Integrity)

Garante que as informações permaneçam corretas e não sejam alteradas de maneira não autorizada.

Exemplos de controles:
- Validação de dados.
- Assinaturas digitais.
- Controle de alterações.
- Hashes criptográficos.

### Disponibilidade (Availability)

Garante que sistemas e informações estejam acessíveis quando necessário.

Exemplos de controles:
- Backups.
- Redundância.
- Monitoramento.
- Proteção contra negação de serviço.
- Planos de recuperação.

Uma vulnerabilidade pode comprometer uma ou mais propriedades da tríade CIA.

## 3. Principais categorias de vulnerabilidades

### SQL Injection

Ocorre quando entradas controladas pelo usuário são incorporadas diretamente em consultas SQL, permitindo que a estrutura ou lógica da consulta seja manipulada.

Prevenção:
- Utilizar consultas parametrizadas.
- Evitar concatenação de entradas em comandos SQL.
- Validar os dados recebidos.
- Aplicar o princípio do menor privilégio às contas do banco de dados.

Referência: CWE-89.

### Cross-Site Scripting (XSS)

Ocorre quando conteúdo não confiável é inserido em páginas web e executado como código no navegador de outro usuário.

Prevenção:
- Codificação adequada de saídas.
- Sanitização de conteúdo quando necessária.
- Utilização de Content Security Policy (CSP).
- Evitar inserção insegura de conteúdo HTML.

Referência: CWE-79.

### Quebra de autenticação

Ocorre quando mecanismos de autenticação apresentam falhas que permitem acesso indevido a contas ou recursos.

Prevenção:
- Armazenamento seguro de senhas com algoritmos apropriados de hash.
- Implementação de políticas de senha.
- Autenticação multifator.
- Proteção contra tentativas automatizadas de login.
- Gerenciamento seguro de sessões.

### Controle de acesso inadequado

Ocorre quando usuários conseguem acessar recursos ou executar operações além das permissões concedidas.

Prevenção:
- Princípio do menor privilégio.
- Verificação de autorização no servidor.
- Separação de funções e responsabilidades.
- Revisão periódica de permissões.

### Configurações inseguras

Ocorrem quando sistemas ou aplicações utilizam configurações que aumentam desnecessariamente sua superfície de ataque.

Prevenção:
- Desabilitar serviços desnecessários.
- Remover credenciais padrão.
- Restringir portas e serviços expostos.
- Manter configurações e componentes atualizados.
- Evitar exposição de informações sensíveis.

## 4. Avaliação de riscos

A avaliação de riscos deve considerar a probabilidade de exploração e o impacto que uma vulnerabilidade pode causar.

### Probabilidade

Representa a possibilidade de uma vulnerabilidade ser explorada.

Considere:
- Facilidade de exploração.
- Exposição do sistema.
- Necessidade de autenticação.
- Complexidade do ataque.
- Existência de técnicas ou ferramentas conhecidas.

### Impacto

Representa as consequências da exploração de uma vulnerabilidade.

Considere:
- Exposição de informações.
- Alteração ou exclusão de dados.
- Comprometimento de contas.
- Indisponibilidade de serviços.
- Impactos operacionais e financeiros.

### Classificação de severidade

A severidade pode ser classificada em:

- Crítica: possibilidade de comprometimento grave do sistema ou de informações importantes.
- Alta: impacto significativo sobre a segurança ou operação.
- Média: impacto moderado ou exploração condicionada a determinados fatores.
- Baixa: impacto limitado.
- Informativa: observação que não representa necessariamente uma vulnerabilidade explorável.

A classificação deve ser justificada com base no contexto e nas evidências disponíveis.

Quando aplicável, utilizar o CVSS para complementar a avaliação técnica da severidade.

## 5. Boas práticas de segurança

### Desenvolvimento seguro

- Validar entradas recebidas de usuários.
- Utilizar consultas parametrizadas.
- Evitar exposição de informações sensíveis.
- Implementar autenticação e autorização adequadas.
- Tratar erros sem revelar detalhes internos do sistema.
- Manter dependências atualizadas.
- Realizar revisões de código.

### Infraestrutura

- Aplicar atualizações de segurança.
- Configurar firewall.
- Restringir serviços expostos.
- Utilizar autenticação segura.
- Monitorar logs e eventos.
- Implementar backups periódicos.
- Aplicar o princípio do menor privilégio.

### Gestão de credenciais

- Não armazenar senhas em texto puro.
- Não compartilhar credenciais.
- Utilizar variáveis de ambiente ou mecanismos apropriados de gerenciamento de segredos.
- Rotacionar credenciais quando necessário.
- Evitar exposição de tokens e chaves em repositórios.

## 6. Referências de segurança

As seguintes fontes podem ser utilizadas para aprofundar análises e validar conceitos:

- OWASP: https://owasp.org/
- OWASP Top 10: https://owasp.org/www-project-top-ten/
- MITRE CWE: https://cwe.mitre.org/
- MITRE ATT&CK: https://attack.mitre.org/
- NIST Cybersecurity Framework: https://www.nist.gov/cyberframework
- CVSS: https://www.first.org/cvss/

## Considerações finais

A identificação de uma vulnerabilidade não significa necessariamente que exista um risco crítico.

Uma análise adequada deve considerar o contexto, as evidências, a probabilidade de exploração e o impacto potencial.

O objetivo da segurança da informação é reduzir riscos, proteger ativos e garantir a confidencialidade, integridade e disponibilidade dos sistemas e informações.