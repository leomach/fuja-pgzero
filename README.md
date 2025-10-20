# 🕹️ Fuja

Um jogo simples feito em Pygame Zero, onde o jogador controla um herói que precisa escapar de monstros que patrulham o cenário. Possui um menu interativo, animações e sistema de som.

## 📖 Sumário

Descrição do Jogo\
Recursos e Funcionalidades\
Pré-requisitos\
Instalação\
Como Jogar\
Controles\
Estrutura do Projeto\
Imagens e Recursos\
Problemas Conhecidos\
Contribuição\
Licença\

## 🧩 Descrição do Jogo

Fuja! é um jogo de sobrevivência em 2D onde o jogador deve evitar monstros que se movimentam aleatoriamente pelo mapa.
O jogador é capaz de se mover em quatro direções e o objetivo é sobreviver o máximo possível sem ser pego.

O jogo conta com:

    1. Menu principal interativo
    2. Botões de início, som e saída
    3. Sistema de animação de sprites
    4. Controle de música e efeitos sonoros
    5. IA básica de patrulha para monstros

## ⚙️ Recursos e Funcionalidades

🎮 Menu Principal com botões clicáveis (Começar, Som, Sair)  
🧍‍♂️ Herói animado com sprites em movimento (andar para cima, baixo, esquerda, direita e parado).  
👾 Monstros com IA simples que patrulham o mapa.  
🎵 Música de fundo e efeitos sonoros para cliques de botão.  
💀 Detecção de colisão entre o herói e os monstros.  
🔄 Sistema de reset que reinicia o jogo quando o jogador é pego.  

## 🧱 Pré-requisitos

Antes de rodar o jogo, instale o Python 3.8+ e a biblioteca Pygame Zero.

```pip install pgzero```

### 🪄 Instalação

Clone ou baixe este repositório:

```git clone https://github.com/leomach/fuja-pgzero.git```

### Acesse a pasta do projeto

```cd fuja-pgzero```

Certifique-se de que as imagens e sons estão na pasta correta (images/ e sounds/).

### Execute o jogo com

```pgzrun my_program.py```

## 🎯 Como Jogar

### No menu principal, clique em

🟢 Começar Jogo — inicia a partida.

🔈 Som — alterna música e efeitos sonoros.

❌ Sair — fecha o jogo.

### Durante o jogo

Mova o personagem com as setas do teclado.

Evite colidir com os monstros.

Pressione ESC para voltar ao menu.

### ⌨️ Controles

| Tecla | Ação |
| --- | --- |
| ⬅️ | Move o herói para a esquerda |
| ➡️ | Move o herói para a direita |
| ⬆️ | Move o herói para cima |
| ⬇️ | Move o herói para baixo |
| ESC | Retorna ao menu principal |

## 📁 Estrutura do Projeto

    fuja-pgzero/
    │
    ├── my_program.py         # Código principal do jogo
    ├── images/               # Pasta com sprites e botões
    │   ├── hero.png
    │   ├── monster.png
    │   ├── start_button.png
    │   ├── sound.png
    │   ├── mute.png
    │   └── tile_0000.png
    │
    ├── music/               # Música
    │   └── musicbackground.wav
    │
    ├── sounds/              # Efeitos Sonoros
    │   └── buttonclick.wav
    │
    └── README.md

## 🧩 Imagens e Recursos

As imagens devem estar na pasta images/ com os seguintes nomes esperados:

- hero – spritesheet do herói
- monster – spritesheet dos monstros
- start_button, sound, mute, exit_button – botões do menu
- tile_0000 – textura do chão

Os efeitos sonoros devem estar em sounds/:

- buttonclick.wav – som de clique

As músicas sonoros devem estar em music/:

- musicbackground.wav – música de fundo

## 🤝 Contribuição

Sinta-se à vontade para contribuir:

- Faça um fork do repositório.

- Crie uma branch para sua modificação (git checkout -b minha-feature).

- Faça o commit (git commit -m 'Adiciona nova feature').

- Envie um pull request.

## 🧾 Licença

Este projeto está sob a licença MIT.
Você pode usar, modificar e distribuir livremente, desde que mantenha os créditos ao autor original.
