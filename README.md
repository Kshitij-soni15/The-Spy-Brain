# 🕵️ The Spy Brain

> 🧠 **Think Smart. Move Carefully. Stay Silent. Reach the Vault.**

**The Spy Brain** is a Python-based strategic spy game where your mission is to reach the vault within **5 moves** while keeping the noise level below the security alarm limit. 🚨

## 🎮 How to Play

The spy starts **60 units away from the vault**.

You have a maximum of **5 valid moves** to reach the vault.

| Move | Key | 🔊 Noise | 📏 Distance Decreased |
|---|---|---:|---:|
| 🥷 Crawl | `C` | +10 | 10 |
| 🏃 Run | `R` | +30 | 25 |
| 🫥 Hide | `H` | -15 | 0 |

### 🧠 Choose Wisely

- **Crawl** → Slow but creates less noise.
- **Run** → Fast but creates much more noise.
- **Hide** → Doesn't reduce distance but helps reduce noise.

> **The fastest move isn't always the smartest move.**

## 🏆 Winning the Game

You win when:

- 📏 Distance left becomes **0**
- 🔊 Noise stays **below 50**
- 🎮 You reach the vault within **5 moves**

If the noise reaches **50 or more**, the security alarm is triggered and you lose. 🚨

If you run out of moves before reaching the vault, you lose. ⏳

## 🛠️ Technologies Used

- 🐍 Python 3
- Conditional Statements
- `for` loops
- `while` loops
- User Input
- Variables
- Basic Game Logic

## ▶️ How to Run

1. Install **Python 3**.
2. Clone this repository.
3. Open the project folder in a terminal.
4. Run:

```bash
python main.py
