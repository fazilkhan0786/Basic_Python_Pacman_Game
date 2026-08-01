<div align="center">

# ᗧ···ᗣ···ᗣ···ᗣ

# PAC-MAN // PYTHON EDITION

### `INSERT COIN → PRESS START → SURVIVE THE MAZE`

<img src="https://img.shields.io/badge/PYTHON-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
<img src="https://img.shields.io/badge/PYGAME-ARCADE-FFD43B?style=for-the-badge"/>
<img src="https://img.shields.io/badge/GENRE-MAZE%20CHASE-FF0055?style=for-the-badge"/>
<img src="https://img.shields.io/badge/STYLE-RETRO%20ARCADE-8A2BE2?style=for-the-badge"/>

<br><br>

<img width="750" src="https://media.giphy.com/media/A8NkSPltT13H2/giphy.gif"/>

### 🟡 `EAT • ESCAPE • SCORE • REPEAT`

*A small Python project inspired by one of the most iconic arcade games ever created.*

</div>

---

## 👾 Welcome to the Maze

The rules are simple.

**Collect the pellets. Navigate the maze. Stay away from the ghosts.**

This project is a lightweight recreation of the classic **Pac-Man-style arcade experience**, developed using **Python and Pygame**.

It demonstrates fundamental game-development concepts including player movement, collision detection, maze navigation, enemy interaction, scoring, and continuous game loops — all wrapped inside a nostalgic arcade experience.

---

## 🕹️ GAME LOOP

```text
             ┌───────────────┐
             │  START GAME   │
             └───────┬───────┘
                     │
                     ▼
               🟡 MOVE PAC-MAN
                     │
              ┌──────┴──────┐
              │             │
              ▼             ▼
         • EAT PELLETS    👻 GHOST
              │             │
              ▼             ▼
         SCORE +1        COLLISION?
              │             │
              │          YES ─────► 💀 GAME OVER
              │
              └─────────────┐
                            ▼
                       KEEP MOVING
                            │
                            ↺
```

---

## 🎮 Gameplay Preview

<div align="center">

<img width="850" src="YOUR_PACMAN_GAMEPLAY.gif"/>

### `HIGH SCORE // DON'T LET THE GHOSTS END YOUR RUN`

</div>

> Replace `YOUR_PACMAN_GAMEPLAY.gif` with a short recording of your actual game. A 10–15 second gameplay GIF will make this repository look far more authentic.

---

## ✦ Arcade Features

<table>
<tr>
<td width="50%" valign="top">

### 🟡 Pac-Man

* Maze-based movement
* Keyboard controls
* Pellet collection
* Collision handling
* Responsive movement

</td>
<td width="50%" valign="top">

### 👻 Ghosts

* Enemy characters
* Maze movement
* Player collision
* Chase mechanics
* Game-over encounters

</td>
</tr>

<tr>
<td width="50%" valign="top">

### 🍒 Gameplay

* Score tracking
* Collectible pellets
* Continuous game loop
* Maze navigation
* Replayable gameplay

</td>
<td width="50%" valign="top">

### ⚙️ Engine

* Python powered
* Pygame rendering
* Keyboard event handling
* 2D collision detection
* Lightweight execution

</td>
</tr>
</table>

---

## ⌨️ Controls

<div align="center">

|  Key  | Movement   |
| :---: | :--------- |
|  `↑`  | Move Up    |
|  `↓`  | Move Down  |
|  `←`  | Move Left  |
|  `→`  | Move Right |
| `ESC` | Exit       |

</div>

---

## 🧠 Behind the Game

```python
while game_running:

    handle_input()

    move_pacman()

    update_ghosts()

    check_collisions()

    collect_pellets()

    update_score()

    render_game()
```

The project follows the fundamental structure of a real-time game loop:

**Input → Update → Collision → Score → Render → Repeat**

---

## 🛠️ Built With

<div align="center">

<img src="https://skillicons.dev/icons?i=python,vscode,git,github"/>

<br><br>

`Python` • `Pygame` • `2D Game Logic` • `Collision Detection`

</div>

---

## 📂 Repository

```text
Pacman-Game/
│
├── assets/
│   ├── pacman/
│   ├── ghosts/
│   ├── maze/
│   └── sounds/
│
├── main.py
├── requirements.txt
└── README.md
```

> Your actual project structure may differ depending on how the game assets and logic are organized.

---

## 🚀 Insert Coin

### 01 // Clone

```bash
git clone https://github.com/yourusername/Pacman-Game.git
```

### 02 // Enter the Maze

```bash
cd Pacman-Game
```

### 03 // Install Pygame

```bash
pip install pygame
```

### 04 // Start

```bash
python main.py
```

And the maze begins.

---

## 🎯 What This Project Demonstrates

```text
Python Fundamentals       ██████████
Game Loops                ██████████
Keyboard Input            ██████████
Collision Detection       ██████████
2D Rendering              ██████████
Game State Management     ██████████
Arcade Mechanics          ██████████
```

---

## 🔮 NEXT LEVEL

Possible future upgrades:

* 👻 Smarter ghost AI
* 🍒 Bonus fruit system
* ⚡ Power pellets
* 🔵 Ghost frightened mode
* ❤️ Multiple lives
* 🏆 Persistent high scores
* 🔊 Retro sound effects
* 🎵 Arcade background music
* 🗺️ Multiple maze layouts
* 📈 Increasing difficulty
* 🎬 Start and game-over screens

---

## 👨‍💻 PLAYER TWO

<div align="center">

### Mohammad Fazil Firojkhan Malek

`Python Developer` × `Creative Coder` × `Game Development`

Building small games to understand the systems behind bigger experiences.

</div>

---

## 📜 License

This project is available under the **MIT License**.

Pac-Man is an intellectual property of its respective rights holders. This repository is an independent educational project inspired by classic maze-chase gameplay and is not affiliated with or endorsed by the original rights holders.

---

<div align="center">

<br>

# ᗧ·························👻

### `GAME OVER?`

### `PRESS START AND TRY AGAIN.`

⭐ Star the repository if you enjoyed the maze.

<br>

<img src="https://capsule-render.vercel.app/api?type=rect&height=7&color=0:FFE500,50:FF0055,100:00FFFF"/>

</div>

