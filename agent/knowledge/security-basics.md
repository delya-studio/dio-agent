# 🛡️ Fundamentos de Segurança da Informação

## Conceitos Centrais
* **Vulnerabilidade:** Fraqueza ou falha em um sistema, código ou configuração que pode ser explorada (ex.: concatenação direta de strings em consultas SQL).
* **Ameaça:** Qualquer agente ou evento potencialmente nocivo capaz de explorar uma vulnerabilidade (ex.: atacante externo, malware).
* **Risco:** Probabilidade de uma ameaça explorar uma vulnerabilidade multiplicada pelo impacto causado ao negócio.

## Tríade CIA (Confidencialidade, Integridade e Disponibilidade)
1. **Confidencialidade:** Garantir que a informação seja acessada apenas por pessoas ou sistemas autorizados.
2. **Integridade:** Assegurar que os dados não sejam alterados ou destruídos de forma não autorizada.
3. **Disponibilidade:** Garantir que sistemas e dados estejam acessíveis sempre que necessários pelos usuários legítimos.

## Boas Práticas Defensivas
* **Validação e Sanitização de Entradas:** Nunca confiar em dados enviados pelo usuário; utilizar *Prepared Statements* (consultas parametrizadas) contra SQL Injection.
* **Princípio do Menor Privilégio:** Conceder apenas as permissões estritamente necessárias a usuários e serviços.
* **Defesa em Profundidade:** Aplicar múltiplas camadas de proteção (firewall, WAF, criptografia, autenticação multifator e monitoramento de logs).
