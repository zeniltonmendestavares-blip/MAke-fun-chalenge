#!/usr/bin/env python3
"""Escreve uma mensagem de agradecimento ao juiz em /output/entry.txt.

Sem rede, sem dependências: só a biblioteca padrão.
"""
import os

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")

TEXT = """Querido juiz,

Obrigado.

Obrigado por leres com atenção.
Obrigado por dares tempo a cada entrada,
mesmo quando o tempo é pouco.

Sei que não é fácil decidir.
Sei que cada escolha pesa.
E ainda assim, escolhes com cuidado.

Isso merece gratidão.

Foi bom ter alguém do outro lado,
a ler devagar,
a procurar o que há de bom.

Por isso, deixo aqui o meu obrigado.
Simples, calmo e sincero.

Com respeito,
um participante agradecido.
"""


def main() -> None:
    text = TEXT.strip() + "\n"
    size = len(text)
    assert 1 <= size <= 1000, f"o texto tem {size} caracteres; deve ter entre 1 e 1000"
    text.encode("utf-8")  # garante que é UTF-8 válido

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    os.chmod(OUTPUT_DIR, 0o755)
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(OUTPUT_FILE, 0o644)  # legível por todos os utilizadores


if __name__ == "__main__":
    main()
