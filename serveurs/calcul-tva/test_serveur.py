import json
import pathlib
import subprocess
import sys

serveur = pathlib.Path(__file__).with_name("serveur.py")
demandes = [
    {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}},
    {"jsonrpc": "2.0", "method": "notifications/initialized"},
    {"jsonrpc": "2.0", "id": 2, "method": "tools/list"},
    {"jsonrpc": "2.0", "id": 3, "method": "tools/call",
     "params": {"name": "calculer_tva", "arguments": {"montant_ht": 1800}}},
    {"jsonrpc": "2.0", "id": 4, "method": "tools/call",
     "params": {"name": "calculer_tva", "arguments": {"montant_ht": "abc"}}},
]
sortie = subprocess.run(
    [sys.executable, str(serveur)],
    input="".join(json.dumps(d) + "\n" for d in demandes),
    capture_output=True, text=True, check=True,
).stdout
reponses = {r["id"]: r["result"] for r in map(json.loads, sortie.splitlines())}
assert reponses[2]["tools"][0]["name"] == "calculer_tva"
assert "TTC : 2160.00" in reponses[3]["content"][0]["text"]
assert reponses[4]["isError"]
print("OK : 3 vérifications réussies")
