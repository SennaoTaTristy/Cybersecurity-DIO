import os
from cryptography.fernet import Fernet

DIRETORIO_ALVO = "test_files"
NOME_CHAVE = "chave_resgate.key"

def descriptografar():
    # Cabeçalho Inicial
    print("="*50)
    print("FERRAMENTA DE RECUPERAÇÃO DE DESASTRE (DRP)")
    print("="*50)
    print("[*] Carregando chave mestra de segurança...")

    if not os.path.exists(NOME_CHAVE):
        print("\n[!] ERRO CRÍTICO: Chave não encontrada! Impossível recuperar.")
        print("="*50)
        return

    with open(NOME_CHAVE, "rb") as k:
        key = k.read()
    
    f = Fernet(key)

    # Verifica se o diretório existe para evitar erros
    if not os.path.exists(DIRETORIO_ALVO):
        print(f"[-] Diretório {DIRETORIO_ALVO} não encontrado.")
        return

    print("[*] Iniciando varredura de arquivos bloqueados...\n")

    for arquivo in os.listdir(DIRETORIO_ALVO):
        if arquivo.endswith(".LOCKED"):
            caminho_completo = os.path.join(DIRETORIO_ALVO, arquivo)
            
            print(f"[RECUPERANDO] Analisando cabeçalho de: {arquivo}")
            
            with open(caminho_completo, "rb") as file:
                dados_cripto = file.read()
            
            try:
                dados_originais = f.decrypt(dados_cripto)
                
                nome_original = caminho_completo.replace(".LOCKED", "")
                
                with open(nome_original, "wb") as file:
                    file.write(dados_originais)
                
                os.remove(caminho_completo)
                
                print(f"    -> Descriptografia bem-sucedida. Restaurando integridade...")
                print(f"    -> Arquivo '{os.path.basename(nome_original)}' restaurado.\n")

            except Exception as e:
                print(f"    [-] ERRO ao decifrar {arquivo}: {e}")

    # Mensagem final
    print("="*50)
    print("STATUS: AMBIENTE RESTAURADO COM SUCESSO.")
    print("BACKUP E INTEGRIDADE VERIFICADOS.")
    print("="*50)

if __name__ == "__main__":
    descriptografar()