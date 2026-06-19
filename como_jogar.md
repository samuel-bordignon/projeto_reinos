# Projeto Reinos

**Criadores:** Samuel Bordignon, Bruno, Luiz e Ryan

## Sobre o Projeto

Projeto desenvolvido para simular a expansão e disputa entre dois reinos em um mapa 15x15 inspirado nos conceitos do Jogo da Vida (autômatos celulares).

Os reinos tentam conquistar territórios vizinhos, enfrentam eventos aleatórios e podem ser fortalecidos pelas ações do jogador ao longo dos turnos.

---

## Como Executar

Abra um terminal na pasta raiz do projeto e execute:

```bash
cd scripts
python main.py
```

---

## Como Jogar

A cada turno serão exibidas as informações da partida e um menu de ações para o jogador.

Escolha uma das opções disponíveis e acompanhe a evolução dos reinos ao longo dos turnos.

### Importante

Para uma melhor experiência, mantenha o terminal aberto durante toda a execução do jogo e acompanhe simultaneamente o arquivo:

```text
data/mundo_final.txt
```

O arquivo é atualizado a cada turno e permite visualizar a evolução do mapa em tempo real enquanto a simulação acontece.

---

## Legenda do Mapa

| Símbolo | Significado      |
| ------- | ---------------- |
| `🟦`     | Reino Azul       |
| `🟥`     | Reino Vermelho   |
| `🗻`     | Montanha         |
| `🟩`     | Território Vazio |
| `🏠`     | Centro de Treinamento |
| `☣️`     | Lepra |

---

## Arquivos Importantes

### `data/mundo.txt`

Contém o estado inicial do mapa utilizado pela simulação.

### `data/mundo_final.txt`

Armazena o estado atual da simulação e o resultado final da partida.

---

## Objetivo

Ao final dos 10 turnos, vence o reino que possuir a maior quantidade de territórios conquistados.

Boa sorte e que o melhor reino prevaleça!
