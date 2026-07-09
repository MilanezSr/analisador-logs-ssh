# Analisador de Logs SSH 

Um script que lê um log de autenticação SSH e detecta possíveis ataques de força bruta.

## Arquivos

- `auth.log` — log de exemplo com logins reais e um "ataque" simulado dos IPs 203.0.113.42 e 198.51.100.7
- `analisador_logs.py` — script comentado passo a passo

## Como rodar

1. Coloque os dois arquivos na mesma pasta
2. No terminal, dentro da pasta: `python analisador_logs.py` e o log de exemplo `auth.log`
3. Rode o script e analise a saída através do arquivo gerado do relatório.

