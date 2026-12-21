#!/usr/bin/env python3
"""Valida a estrutura mínima do arquivo de configuração da cidade."""

import json
import sys
from pathlib import Path


AREAS_OBRIGATORIAS = [
    "projeto",
    "cidade",
    "recorte",
    "orgaos",
    "fontes",
    "orcamento",
    "vereadores",
    "metodologia",
    "publicacao",
]


def main() -> int:
    if len(sys.argv) != 2:
        print("Uso esperado, python3 scripts/validar_config.py caminho-do-config.json")
        return 2

    caminho = Path(sys.argv[1])
    try:
        dados = json.loads(caminho.read_text(encoding="utf-8"))
    except Exception as erro:
        print(f"JSON inválido em {caminho}, {erro}")
        return 1

    erros = []
    for area in AREAS_OBRIGATORIAS:
        if area not in dados:
            erros.append(f"Área obrigatória ausente, {area}")

    pesos = dados.get("metodologia", {}).get("ranking_pesos", {})
    soma = sum(pesos.values()) if isinstance(pesos, dict) else 0
    if soma != 100:
        erros.append(f"Pesos do ranking somam {soma}, esperado 100")

    vereadores = dados.get("vereadores", [])
    if not isinstance(vereadores, list) or not vereadores:
        erros.append("Lista de vereadores vazia ou inválida")

    if erros:
        for erro in erros:
            print(erro)
        return 1

    print(f"Configuração válida, {caminho}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
