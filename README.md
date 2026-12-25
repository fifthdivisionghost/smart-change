<div align="center">

# 🪙 Smart Change

**Gives change with the fewest notes and coins, and shows when the greedy method gets it wrong.**

<a href="https://github.com/fifthdivisionghost/smart-change/actions/workflows/tests.yml"><img alt="Test status" src="https://github.com/fifthdivisionghost/smart-change/actions/workflows/tests.yml/badge.svg"></a>
<img alt="python: 3.8+" src="https://img.shields.io/badge/python-3.8%2B-eab308?style=flat-square">
<img alt="dependencies: none" src="https://img.shields.io/badge/dependencies-none-eab308?style=flat-square">

<img src="assets/demo.svg" alt="Smart Change running in a terminal">

</div>

## ✨ Features

- Greedy change for Indian notes and coins
- Compares greedy with the true best answer for any set of coins
- Works out boxes needed using ceiling division

## 🚀 Quick start

```bash
git clone https://github.com/fifthdivisionghost/smart-change.git
cd smart-change
python3 main.py
```

Needs Python 3.8 or newer. There is nothing to install.

## 🧩 Python concepts used

`Floor and ceiling division` · `Greedy choices` · `Nested loops` · `Edge cases` · `Dictionaries`

## 📁 Project layout

| File | What it holds |
| --- | --- |
| [`change.py`](change.py) | The logic, with no input or printing |
| [`main.py`](main.py) | Menus, prompts and printing |
| [`test_change.py`](test_change.py) | Unit tests |

## 🧪 Tests

```bash
python3 -m unittest
```

The same tests run on GitHub for Python 3.8 and 3.13 after every push.
