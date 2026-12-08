python-port-scanner 

Scanner de portas TCP simples, escrito em Python para estudar como funcionam redes, sockets e a varredura de portas. É a mesma ideia por trás do Nmap, em versão mínima e fácil de ler.

> **Aviso:** use esta ferramenta apenas em máquinas suas, em laboratórios (como o Hack The Box) ou em alvos que autorizam testes, como `scanme.nmap.org`. Escanear sistemas sem autorização pode ser ilegal.

O que ele faz

Testa uma faixa de portas (por exemplo, de 1 até 1024)
Testa portas específicas (por exemplo, 22, 80 e 443)
Mostra se cada porta está **aberta** ou **fechada**
Usa timeout de 1 segundo por porta, para não travar em portas filtradas
Não precisa instalar nada além do Python (usa só a biblioteca padrão)

Requisitos

Python 3.6 ou superior

Como usar

```bash
git clone https://github.com/SEU-USUARIO/python-port-scanner.git
cd python-port-scanner
python3 scanner.py
```

O programa pergunta o IP e o modo de varredura:

Modo Entrada Exemplo 

1 Porta inicial (X) e final (Y), as duas incluídas | `7998` e `8002` |
2 Lista de portas separadas por vírgula | `22,80,443` |

Exemplo de saída:

```
$ python3 scanner.py
Digite o IP que deseja testar: 127.0.0.1
Como deseja varrer? 1) X até Y  2) X,Y,Z: 1
Digite o X: 7998
Digite o Y: 8002
porta 7998: fechada
porta 7999: fechada
porta 8000: aberta
porta 8001: fechada
porta 8002: fechada
```

Como funciona

1 Cria um socket novo a cada loop.
2 Define um timeout de 1 segundo com `settimeout`.
3 Tenta conectar com `connect_ex`, que devolve `0` quando a conexão funciona (porta aberta) e outro número quando não funciona.
4 Fecha o socket com `close()` e mostra o resultado.

Limitações conhecidas

Portas filtradas (com firewall) e fechadas aparecem do mesmo jeito, como "fechada"
Testa uma porta por vez, então faixas grandes ficam lentas
Só funciona com TCP
Não valida a entrada: digitar texto onde se espera um número gera erro

Objetivo do projeto

Projeto para fins educacionais, feito durante meus estudos de cibersegurança e redes.
