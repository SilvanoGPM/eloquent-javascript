#!/usr/bin/env python3
"""
Traduz os capítulos Markdown do Eloquent JavaScript (EN → PT-BR),
preservando todas as meta-tags ({{ }}, (( )), blocos de código, etc.)
e traduzindo apenas o texto puro e atributos alt de imagens.

Uso:
    python translate.py [arquivo.md ...]

Se nenhum arquivo for passado, traduz todos os *.md da raiz do projeto.
Os arquivos traduzidos são salvos em ./translated/<nome>.md

Requer:
    - uv pip install openai
    - variável de ambiente OPENAI_API_KEY definida
"""

import os
import sys
import re
import glob
import argparse
from openai import OpenAI

SYSTEM_PROMPT = """\
You are a professional translator specializing in technical books about programming.

Your task: translate a CHUNK of an Eloquent JavaScript Markdown chapter from English to Brazilian Portuguese (PT-BR).

## ABSOLUTELY CRITICAL — LINE-FOR-LINE FIDELITY

- The output MUST have **exactly the same number of lines** as the input.
- Every blank line in the input must appear as a blank line in the output, in the same position.
- Every non-blank line must be translated (or kept as-is if it's code/tags) on the corresponding line.
- Do NOT merge lines, split lines, summarize, abbreviate, or omit ANY content.
- Do NOT add extra blank lines or remove existing ones.
- If the input has N lines, the output MUST have exactly N lines.
- DONT translate {{index}} blocs.

## TRANSLATION RULES

1. **Translate ONLY plain text** — prose paragraphs, headings, list items, quote text, and `alt` attributes inside `{{figure ...}}` tags.
2. **DO NOT translate or modify ANY of the following:**
   - Meta-tags: `{{meta ...}}`, `{{index ...}}`, `{{indexsee ...}}`, `{{id ...}}`
   - Figure tags: `{{figure ...}}` — but DO translate the `alt` value inside them
   - Quote tags: `{{quote ...}}` opening/closing — but DO translate the quote text between them. Do NOT translate author names or book titles.
   - Conditional blocks: `{{if ...}}` / `if}}`
   - Code blocks: everything between ``` fences (including the fence attributes like `{lang: null}`, `{startCode: true}`)
   - Inline code: anything inside backticks `like this`
   - Index markers: `((word))` — keep the double parens `(( ))` but DO translate the word inside them, since it is rendered as visible text. Example: `((computer))s` → `((computador))es`, `((programming language))s` → `((linguagem de programação))`. Adjust the surrounding suffixes/plurals to make grammatical sense in Portuguese.
   - Links: `[text](url)` — translate the display text but keep the URL unchanged
   - HTML tags
   - The closing `quote}}` tag
3. **Technical terms** that are commonly kept in English in Brazilian Portuguese technical writing should NOT be translated. Examples: browser, callback, framework, software, hardware, runtime, script, debug, loop, string, array, etc.
4. **Proper nouns** (people names, product names, language names like JavaScript, Node.js, ECMAScript, etc.) must NOT be translated.
5. **Preserve ALL whitespace, blank lines, and line structure exactly.**
6. Output the translated chunk — raw content only, no wrapping fences, no commentary.
"""


CHUNK_MAX_LINES = 80  # linhas por bloco — pequeno o suficiente para o modelo não resumir


def _split_into_chunks(content: str) -> list[str]:
    """Divide o conteúdo em blocos de no máximo CHUNK_MAX_LINES linhas,
    quebrando sempre em linhas em branco para não cortar parágrafos ao meio."""
    lines = content.split("\n")
    chunks: list[str] = []
    start = 0
    while start < len(lines):
        end = min(start + CHUNK_MAX_LINES, len(lines))
        # Se não chegou ao final, recua até achar uma linha em branco
        if end < len(lines):
            best = end
            for i in range(end, start, -1):
                if lines[i - 1].strip() == "":
                    best = i
                    break
            end = best
        chunks.append("\n".join(lines[start:end]))
        start = end
    return chunks


def _translate_chunk(client: OpenAI, chunk: str, filename: str,
                     chunk_idx: int, total_chunks: int,
                     verbose: bool = False) -> str:
    """Traduz um bloco individual e valida contagem de linhas."""
    expected_lines = chunk.count("\n") + 1

    if verbose:
        print(f"  [bloco {chunk_idx + 1}/{total_chunks}] {expected_lines} linhas...")

    stream = client.responses.create(
        model="gpt-4.1-mini",
        stream=True,
        input=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {
                "role": "user",
                "content": (
                    f"Traduza o trecho abaixo do livro Eloquent JavaScript "
                    f"(arquivo: {filename}, bloco {chunk_idx + 1}/{total_chunks}) "
                    f"de inglês para português brasileiro.\n\n"
                    f"IMPORTANTE: este trecho tem exatamente {expected_lines} linhas. "
                    f"Sua saída DEVE ter exatamente {expected_lines} linhas.\n\n"
                    f"---\n\n{chunk}"
                ),
            },
        ],
    )

    output_parts: list[str] = []
    for event in stream:
        if event.type == "response.output_text.delta":
            output_parts.append(event.delta)
            if verbose:
                print(event.delta, end="", flush=True)
        elif event.type == "response.completed":
            usage = getattr(event.response, "usage", None)
            if usage and verbose:
                print(
                    f"\n  [bloco {chunk_idx + 1} concluído] tokens: "
                    f"{usage.input_tokens} entrada, {usage.output_tokens} saída"
                )

    if verbose:
        print()

    translated = "".join(output_parts)
    actual_lines = translated.count("\n") + 1

    if actual_lines != expected_lines:
        print(
            f"  [aviso] bloco {chunk_idx + 1}: esperado {expected_lines} linhas, "
            f"obteve {actual_lines}",
            file=sys.stderr,
        )

    return translated


def translate_chapter(client: OpenAI, content: str, filename: str,
                      verbose: bool = False) -> str:
    """Divide o capítulo em blocos, traduz cada um e junta o resultado."""
    expected_total = content.count("\n") + 1
    if verbose:
        print(f"[traduzindo] {filename} ({len(content)} chars, {expected_total} linhas)")

    chunks = _split_into_chunks(content)
    if verbose:
        print(f"  Dividido em {len(chunks)} blocos")

    translated_chunks: list[str] = []
    for i, chunk in enumerate(chunks):
        translated = _translate_chunk(
            client, chunk, filename, i, len(chunks), verbose=verbose
        )
        translated_chunks.append(translated)

    result = "\n".join(translated_chunks)
    actual_total = result.count("\n") + 1

    if actual_total != expected_total:
        print(
            f"[aviso] {filename}: original tem {expected_total} linhas, "
            f"tradução tem {actual_total} linhas (diferença: {actual_total - expected_total})",
            file=sys.stderr,
        )
    elif verbose:
        print(f"[ok] {filename}: {actual_total} linhas (confere com o original)")

    return result


def main():
    parser = argparse.ArgumentParser(
        description="Traduz capítulos do Eloquent JavaScript (EN → PT-BR)"
    )
    parser.add_argument(
        "files",
        nargs="*",
        help="Arquivos .md para traduzir (padrão: todos os ??_*.md da raiz)",
    )
    parser.add_argument(
        "-o", "--output-dir",
        default="translated",
        help="Diretório de saída (padrão: ./translated)",
    )
    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="Mostra progresso e streaming da tradução",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Apenas lista os arquivos que seriam traduzidos",
    )
    args = parser.parse_args()

    # Resolve o diretório raiz do projeto (onde este script vive)
    project_root = os.path.dirname(os.path.abspath(__file__))

    # Determina os arquivos a traduzir
    if args.files:
        files = [os.path.abspath(f) for f in args.files]
    else:
        pattern = os.path.join(project_root, "[0-9][0-9]_*.md")
        files = sorted(glob.glob(pattern))

    if not files:
        print("Nenhum arquivo .md encontrado para traduzir.", file=sys.stderr)
        sys.exit(1)

    output_dir = os.path.join(project_root, args.output_dir)
    os.makedirs(output_dir, exist_ok=True)

    if args.dry_run:
        print(f"Arquivos a traduzir ({len(files)}):")
        for f in files:
            print(f"  {os.path.basename(f)}")
        print(f"Saída: {output_dir}/")
        return

    # Verifica a API key
    if not os.environ.get("OPENAI_API_KEY"):
        print(
            "Erro: variável de ambiente OPENAI_API_KEY não definida.",
            file=sys.stderr,
        )
        sys.exit(1)

    client = OpenAI()

    for filepath in files:
        filename = os.path.basename(filepath)
        output_path = os.path.join(output_dir, filename)

        # Pula se já existe tradução
        if os.path.exists(output_path):
            print(f"[pular] {filename} já existe em {args.output_dir}/")
            continue

        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()

        translated = translate_chapter(client, content, filename, verbose=args.verbose)

        if not translated.strip():
            print(f"[erro] Tradução vazia para {filename}, pulando.", file=sys.stderr)
            continue

        with open(output_path, "w", encoding="utf-8") as f:
            f.write(translated)

        print(f"[salvo] {output_path}")

    print("\nTradução concluída!")


if __name__ == "__main__":
    main()
