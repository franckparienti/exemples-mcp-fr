#!/usr/bin/env python3
"""Serveur MCP minimal (stdio, sans dépendance) : calcul de TVA."""
import json
import sys
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP

OUTIL = {
    "name": "calculer_tva",
    "description": "Calcule la TVA et le total TTC à partir d'un montant HT.",
    "inputSchema": {
        "type": "object",
        "properties": {
            "montant_ht": {"type": "number", "description": "Montant hors taxes en euros"},
            "taux": {"type": "number", "description": "Taux de TVA en pourcentage", "default": 20},
        },
        "required": ["montant_ht"],
    },
}


def calculer(arguments):
    centime = Decimal("0.01")
    ht = Decimal(str(arguments["montant_ht"])).quantize(centime, ROUND_HALF_UP)
    taux = Decimal(str(arguments.get("taux", 20)))
    tva = (ht * taux / 100).quantize(centime, ROUND_HALF_UP)
    return f"HT : {ht} € | TVA {taux} % : {tva} € | TTC : {ht + tva} €"


def traiter(methode, params):
    if methode == "initialize":
        return {
            "protocolVersion": params.get("protocolVersion", "2025-06-18"),
            "capabilities": {"tools": {}},
            "serverInfo": {"name": "calcul-tva", "version": "1.0.0"},
        }
    if methode == "ping":
        return {}
    if methode == "tools/list":
        return {"tools": [OUTIL]}
    if methode == "tools/call" and params.get("name") == OUTIL["name"]:
        try:
            texte, erreur = calculer(params.get("arguments", {})), False
        except (KeyError, InvalidOperation):
            texte, erreur = "montant_ht et taux doivent être des nombres.", True
        return {"content": [{"type": "text", "text": texte}], "isError": erreur}
    return None


def main():
    for ligne in sys.stdin:
        message = json.loads(ligne)
        if "id" not in message:  # notification : aucune réponse attendue
            continue
        resultat = traiter(message.get("method"), message.get("params") or {})
        reponse = {"jsonrpc": "2.0", "id": message["id"]}
        if resultat is None:
            reponse["error"] = {"code": -32601, "message": "Méthode ou outil inconnu"}
        else:
            reponse["result"] = resultat
        print(json.dumps(reponse), flush=True)


if __name__ == "__main__":
    main()
