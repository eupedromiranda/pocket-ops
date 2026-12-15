from datetime import datetime
from pathlib import Path
import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2:1b"
NOTES_FILE = Path("notes/notas.txt")


def salvar_nota() -> None:
    print("\n--- Novo registro de nota ---")
    texto = input("Digite a anotação que deseja salvar (ou Enter para cancelar):\n> ").strip()

    if not texto:
        print("Nota vazia; nada foi salvo.")
        return

    NOTES_FILE.parent.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with NOTES_FILE.open("a", encoding="utf-8") as arquivo:
        arquivo.write(f"[{timestamp}]\n{texto}\n{'-' * 40}\n")

    print(f"Nota salva localmente em '{NOTES_FILE}'.")


def conversar_ia() -> None:
    print("\n--- Assistente IA offline (digite 'sair' para voltar) ---")

    while True:
        try:
            pergunta = input("\nVocê: ").strip()
        except KeyboardInterrupt:
            print("\nVoltando ao menu principal...")
            break

        if not pergunta:
            continue

        if pergunta.lower() == "sair":
            break

        payload = {
            "model": MODEL_NAME,
            "prompt": pergunta,
            "stream": False,
        }

        try:
            print("Pocket-Ops: Pensando...", end="\r", flush=True)
            resposta = requests.post(OLLAMA_URL, json=payload, timeout=120)
            print(" " * 35, end="\r", flush=True)

            if resposta.status_code == 200:
                dados = resposta.json()
                texto_ia = dados.get("response", "").strip()
                print(f"Pocket-Ops: {texto_ia or '(resposta vazia)'}")
            else:
                print(f"Pocket-Ops: Erro na API do Ollama (HTTP {resposta.status_code}).")

        except requests.exceptions.ConnectionError:
            print(" " * 35, end="\r", flush=True)
            print("Pocket-Ops: Erro! O serviço do Ollama não está rodando em localhost:11434.")
        except requests.exceptions.Timeout:
            print(" " * 35, end="\r", flush=True)
            print("Pocket-Ops: Tempo limite esgotado ao aguardar resposta do modelo.")
        except requests.exceptions.RequestException as erro:
            print(" " * 35, end="\r", flush=True)
            print(f"Pocket-Ops: Falha na requisição: {erro}")


def main() -> None:
    while True:
        print("\n==========================================")
        print("   Pocket-Ops - Kit Offline e Contingência")
        print("==========================================")
        print("[1] Conversar com Assistente IA")
        print("[2] Escrever Nota de Texto")
        print("[3] Sair do Sistema")

        try:
            opcao = input("\nEscolha uma opção: ").strip()
        except KeyboardInterrupt:
            print("\nEncerrando o Pocket-Ops de forma segura...")
            break

        if opcao == "1":
            conversar_ia()
        elif opcao == "2":
            salvar_nota()
        elif opcao == "3":
            print("Encerrando o Pocket-Ops de forma segura...")
            break
        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    main()
