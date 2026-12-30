# Installation

Prérequis : Python 3.9 ou plus, Claude Code. Aucune bibliothèque à installer.

```bash
git clone https://github.com/franckparienti/exemples-mcp-fr
cd exemples-mcp-fr
python3 serveurs/calcul-tva/test_serveur.py
claude mcp add calcul-tva -- python3 "$PWD/serveurs/calcul-tva/serveur.py"
```

Demandez ensuite à Claude : « Calcule la TVA sur 1 800 € HT. »
