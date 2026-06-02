# 🔐 Password Generator

A secure password generator with multiple modes: random passwords, memorable passphrases, PINs, and bulk generation. Includes password strength checker. Zero dependencies.

![Python](https://img.shields.io/badge/Python-3.7+-blue?logo=python)
![Security](https://img.shields.io/badge/Crypto-Secure-green?logo=letsencrypt)
![No Dependencies](https://img.shields.io/badge/Dependencies-None-brightgreen)
![License](https://img.shields.io/badge/License-MIT-green)

## 📸 Screenshots

<p align="center">
  <img src="images/menu.png" width="400" alt="Password Generator Menu">
  <img src="images/2.png" width="400" alt="Generated Password">
</p>

## ✨ Features

- 🔐 **Random Passwords** — Cryptographically secure (uses `secrets` module)
- 📝 **Passphrases** — Memorable word combinations (correct-horse-battery-staple)
- 🔢 **PIN Generator** — Numeric PINs of any length
- 📦 **Bulk Generate** — Create multiple passwords at once
- 💪 **Strength Checker** — Check any password's strength
- ⚙️ **Customizable** — Length, uppercase, lowercase, digits, symbols
- 🖥️ **CLI Support** — `python main.py 32` for quick generation
- 🚀 **Zero Dependencies** — Pure Python standard library

## 🚀 Usage

```bash
git clone https://github.com/yourusername/password-generator-python.git
cd password-generator-python
python main.py
```

**Quick CLI:**
```bash
python main.py 20    # Generate 20-char password
```

**Windows:** Double-click `START.bat`

## 📖 Modes

| Mode | Description | Example |
|------|-------------|---------|
| Random | Standard secure password | `K#9mP$vL2@nX8&qR` |
| Passphrase | Memorable words | `tiger-ocean-crystal-42` |
| PIN | Numeric only | `847293` |
| Bulk | Multiple at once | 5-10 passwords |
| Strength Check | Analyze any password | Score + tips |

## 📁 Project Structure

```
password-generator-python/
├── main.py         # Generator script
├── START.bat       # Windows launcher
└── images/         # Screenshots
```

## 🔒 Security

- Uses Python's `secrets` module (cryptographically secure)
- Ensures character diversity (at least one from each category)
- No passwords stored or transmitted

## ⚠️ Disclaimer

For personal use. Never share generated passwords. Use a password manager to store them.

## 📄 License

MIT License

## ⭐ Star This Repo

If useful, give it a ⭐!
