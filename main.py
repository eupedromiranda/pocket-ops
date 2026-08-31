import os
import requests
import json

def salvar_nota():
    print("\n--- Novo registro de nota ---")
    texto = input("Digite a anotação que deseja salvar:\n> ")
    nome_arquivo = "notas.txt"
    
    with open(nome_arquivo, "a", encoding="utf-8") as arquivo:
        arquivo.write(f"{texto}\n{'-'*30}\n")
    print("Nota salva localmente com sucesso")

def conversar_ia():
    print("\n--- Assistente I.A offline (Digite 'sair' para voltar) ---")
    url = "http://localhost:11434/api/generate"
    
    while True:
        pergunta = input("\nVocê: ")
        if pergunta.lower() == 'sair':
            break
        
        # Dados que o Ollama precisa para processar
        payload = {
            "model": "llama3.2:1b",
            "prompt": pergunta,
            "stream": False # Retorna a resposta de uma vez só
        }
        
        try:
            print("SACI: Pensando...", end="\r")
            resposta = requests.post(url, json=payload)
            
            if resposta.status_code == 200:
                # Extrai o texto da resposta da IA
                texto_ia = resposta.json().get("response", "")
                print(f"SACI: {texto_ia}")
            else:
                print(f"SACI: Erro na API (Status: {resposta.status_code})")
                
        except requests.exceptions.ConnectionError:
            print("SACI: Erro! O motor Ollama não está rodando em segundo plano.")

def main():
    while True:
        print("\n==========================================")
        print("   SACI - Sistema Autônomo de Contingência")
        print("==========================================")
        print("[1] Conversar com Assistente IA")
        print("[2] Escrever Nota de Texto")
        print("[3] Sair do Sistema")
        
        opcao = input("\nEscolha uma opção: ")
        
        if opcao == "1":
            conversar_ia()
        elif opcao == "2":
            salvar_nota()
        elif opcao == "3":
            print("Desligando o SACI de forma segura...")
            break
        else:
            print("Opção inválida. Tente novamente.")

if __name__ == "__main__":
    main()
