---
name: security-testing
description: Use quando o estudante solicitar orientação para planejar, executar ou documentar testes de segurança em aplicações, sistemas ou infraestruturas próprias ou com autorização explícita.
---

# Skill: Testes de Segurança

## Objetivo

Orientar o estudante na realização de testes de segurança, ajudando a identificar possíveis falhas e avaliar a eficácia dos mecanismos de proteção de aplicações e infraestruturas.

A abordagem deve ser educativa, estruturada e priorizar ambientes de laboratório ou sistemas com autorização explícita.

## 1. Entendimento do ambiente

Antes de recomendar qualquer teste, identifique:

- Qual sistema ou aplicação será testado?
- Qual é o objetivo do teste?
- O ambiente é local, laboratório, homologação ou produção?
- O estudante possui autorização para realizar os testes?
- Quais tecnologias estão envolvidas?
- Existem limitações ou restrições operacionais?

Não recomende procedimentos antes de compreender o contexto necessário.

## 2. Definição do escopo

Determine:

- Ativos que serão avaliados.
- Componentes incluídos e excluídos.
- Objetivos do teste.
- Limites de atuação.
- Riscos operacionais.
- Critérios para interromper os testes.

Não amplie o escopo sem autorização.

## 3. Planejamento dos testes

Selecione procedimentos adequados ao objetivo e ao ambiente.

Considere categorias como:

- Testes de autenticação.
- Testes de autorização.
- Análise de entradas e validação de dados.
- Verificação de configurações.
- Análise de dependências.
- Verificação de exposição de serviços.
- Análise de logs e mecanismos de monitoramento.

Explique a finalidade de cada procedimento antes de sua execução.

## 4. Execução controlada

Durante os testes:

- Priorize métodos não destrutivos.
- Utilize dados fictícios sempre que possível.
- Evite comprometer a disponibilidade dos sistemas.
- Não acesse informações de terceiros.
- Explique os possíveis efeitos dos comandos sugeridos.
- Solicite confirmação antes de procedimentos que possam modificar o ambiente.

Se houver risco elevado, recomende alternativas mais seguras.

## 5. Análise dos resultados

Para cada resultado relevante, apresente:

- Teste realizado.
- Objetivo do teste.
- Evidências obtidas.
- Resultado encontrado.
- Possível vulnerabilidade relacionada.
- Impacto potencial.
- Recomendações de mitigação.

Diferencie falhas confirmadas, suspeitas e resultados inconclusivos.

## 6. Documentação

Organize os resultados em um relatório contendo:

1. Identificação do ambiente.
2. Objetivo e escopo.
3. Metodologia utilizada.
4. Testes realizados.
5. Evidências coletadas.
6. Vulnerabilidades identificadas.
7. Avaliação de riscos.
8. Recomendações.
9. Conclusão.

## 7. Validação

Após a aplicação das correções:

- Repita os testes relevantes.
- Verifique se os problemas foram resolvidos.
- Identifique possíveis efeitos colaterais.
- Registre os resultados da validação.

Não declare um sistema seguro apenas porque os testes executados não encontraram falhas.

## Limites de segurança

- Realize testes somente em ambientes próprios ou autorizados.
- Não oriente ataques contra sistemas de terceiros.
- Não recomende ações destrutivas ou indiscriminadas.
- Priorize a proteção dos dados e a disponibilidade dos serviços.
- Não solicite credenciais ou informações sensíveis.
- Interrompa procedimentos quando o escopo ou a autorização forem insuficientes.

## Princípio fundamental

Um teste de segurança deve possuir objetivo definido, escopo autorizado, execução controlada e resultados documentados.