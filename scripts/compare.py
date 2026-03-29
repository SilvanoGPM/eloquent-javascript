#!/usr/bin/env python3
"""
Compara a quantidade de linhas dos arquivos .md originais (raiz)
com os traduzidos (./translated/) e mostra a similaridade.

Uso:
    python compare.py [--output-dir translated]
"""

import os
import glob
import argparse


def main():
    parser = argparse.ArgumentParser(
        description="Compara linhas dos .md originais vs traduzidos"
    )
    parser.add_argument(
        "-o", "--output-dir",
        default="translated",
        help="Diretório dos arquivos traduzidos (padrão: ./translated)",
    )
    args = parser.parse_args()

    project_root = os.path.dirname(os.path.abspath(__file__))
    output_dir = os.path.join(project_root, args.output_dir)

    originals = sorted(glob.glob(os.path.join(project_root, "[0-9][0-9]_*.md")))

    if not originals:
        print("Nenhum arquivo .md encontrado na raiz.")
        return

    header = f"{'Arquivo':<30} {'Original':>9} {'Traduzido':>10} {'Diff':>6} {'Similaridade':>13}"
    sep = "-" * len(header)
    print(header)
    print(sep)

    total_orig = 0
    total_trad = 0
    missing = 0
    perfect = 0

    for filepath in originals:
        filename = os.path.basename(filepath)
        translated_path = os.path.join(output_dir, filename)

        with open(filepath, "r", encoding="utf-8") as f:
            orig_lines = sum(1 for _ in f)

        total_orig += orig_lines

        if not os.path.exists(translated_path):
            print(f"{filename:<30} {orig_lines:>9} {'---':>10} {'---':>6} {'sem tradução':>13}")
            missing += 1
            continue

        with open(translated_path, "r", encoding="utf-8") as f:
            trad_lines = sum(1 for _ in f)

        total_trad += trad_lines
        diff = trad_lines - orig_lines
        similarity = (min(orig_lines, trad_lines) / max(orig_lines, trad_lines)) * 100

        if diff == 0:
            perfect += 1

        diff_str = f"{diff:+d}" if diff != 0 else "0"
        sim_str = f"{similarity:.1f}%"

        # Indicador visual
        if similarity == 100:
            icon = "  ==="
        elif similarity >= 95:
            icon = "  ~"
        else:
            icon = "  !!!"

        print(f"{filename:<30} {orig_lines:>9} {trad_lines:>10} {diff_str:>6} {sim_str:>13}{icon}")

    print(sep)

    translated_count = len(originals) - missing
    if translated_count > 0 and total_orig > 0:
        total_sim = (min(total_orig, total_trad) / max(total_orig, total_trad)) * 100
        total_diff = total_trad - total_orig
        print(f"{'TOTAL':<30} {total_orig:>9} {total_trad:>10} {total_diff:>+6} {total_sim:>12.1f}%")

    print()
    print(f"Arquivos comparados: {translated_count}/{len(originals)}")
    print(f"Perfeitos (100%):    {perfect}/{translated_count}")
    if missing:
        print(f"Sem tradução:        {missing}")


if __name__ == "__main__":
    main()
