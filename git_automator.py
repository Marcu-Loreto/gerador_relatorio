#!/usr/bin/env python3
"""
Git Automator - Commit e Push automático
Garante que TODAS as alterações sejam commitadas
"""

import subprocess
import sys
from pathlib import Path


def run(cmd, capture=True):
    """Executa comando shell"""
    result = subprocess.run(cmd, shell=True, capture_output=capture, text=True)
    return result.returncode, result.stdout, result.stderr


def main():
    print("=" * 60)
    print("GIT AUTOMATOR - Commit e Push")
    print("=" * 60)
    print()

    # Verificar argumentos
    msg = "feat: adiciona git-automator para automação de commits"
    if len(sys.argv) > 1:
        msg = " ".join(sys.argv[1:])

    # 1. Verificar status atual
    print("1️⃣ Verificando status...")
    code, out, err = run("git status --porcelain")
    if out.strip():
        print("   Alterações encontradas:")
        for line in out.strip().split("\n"):
            print(f"   {line}")
    else:
        print("   Nenhuma alteração encontrada")
        print("\n✅ Tudo já está commitado!")
        return

    print()

    # 2. Stage TODOS os arquivos
    print("2️⃣ Fazendo git add -A (TODOS os arquivos)...")
    code, out, err = run("git add -A")
    if code != 0:
        print(f"   ❌ Erro: {err}")
        return
    print("   ✅ Arquivos adicionados")

    print()

    # 3. Mostrar o que será commitado
    print("3️⃣ Alterações a serem commitadas:")
    code, out, err = run("git diff --staged --stat")
    print(out if out else "   Nenhuma")

    print()

    # 4. Criar commit
    print(f"📝 Criando commit: {msg}")
    code, out, err = run(f'git commit -m "{msg}"')
    if code != 0:
        print(f"   ❌ Erro: {err}")
        return
    print("   ✅ Commit criado")

    print()

    # 5. Push
    print("4️⃣ Fazendo push...")
    code, out, err = run("git push origin master")
    if code != 0:
        print(f"   ❌ Erro: {err}")
        return
    print("   ✅ Push realizado!")

    print()

    # 6. Status final
    print("5️⃣ Status final:")
    run("git status")


if __name__ == "__main__":
    main()
