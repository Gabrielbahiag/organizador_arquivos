
import os
import shutil
import time
from datetime import datetime


PASTA_ALVO = r"C:\your\path\here"
DIAS_RETENCAO = 15


EXTENSOES = {
    
    '.jpg': 'Imagens', '.jpeg': 'Imagens', '.png': 'Imagens', '.gif': 'Imagens',
    '.pdf': 'Documentos', '.docx': 'Documentos', '.txt': 'Documentos', '.xlsx': 'Planilhas', '.csv': 'Planilhas',
    '.exe': 'Instaladores', '.msi': 'Instaladores', '.zip': 'Compactados', '.rar': 'Compactados'
}



def criar_log(mensagem):
    data_hora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    with open(os.path.join(PASTA_ALVO, "log_organizacao.txt"), "a") as log:
        log.write(f"[{data_hora}] {mensagem}\n")
    print(f"[{data_hora}] {mensagem}")

def organizar_pasta():
    if not os.path.exists(PASTA_ALVO):
        print(f"Erro: A pasta {PASTA_ALVO} não existe.")
        return

    arquivos = os.listdir(PASTA_ALVO)

    for arquivo in arquivos:
        caminho_arquivo = os.path.join(PASTA_ALVO, arquivo)

        if os.path.isdir(caminho_arquivo) or arquivo == "log_organizacao.txt" or arquivo.endswith(".py"):
            continue

        _, extensao = os.path.splitext(arquivo)
        extensao = extensao.lower()

        if extensao in EXTENSOES:
            pasta_destino_nome = EXTENSOES[extensao]
            pasta_destino_caminho = os.path.join(PASTA_ALVO, pasta_destino_nome)

            if not os.path.exists(pasta_destino_caminho):
                os.makedirs(pasta_destino_caminho)
                criar_log(f"Pasta criada: {pasta_destino_nome}")

            novo_caminho = os.path.join(pasta_destino_caminho, arquivo)

            if os.path.exists(novo_caminho):
                base, ext = os.path.splitext(arquivo)
                novo_caminho = os.path.join(pasta_destino_caminho, f"{base}_copy{ext}")

            try:
                shutil.move(caminho_arquivo, novo_caminho)
                criar_log(f"Movido: {arquivo} -> {pasta_destino_nome}")
            except Exception as e:
                criar_log(f"Erro ao mover {arquivo}: {e}")

def verificar_limpeza():
    
    if os.path.exists(PASTA_ALVO):
        for arquivo in os.listdir(PASTA_ALVO):
            if arquivo.endswith('.tmp'):
                try:
                    os.remove(os.path.join(PASTA_ALVO, arquivo))
                    criar_log(f" Lixo removido: {arquivo}")
                except Exception as e:
                    criar_log(f"Erro ao deletar {arquivo}: {e}")

    pasta_instaladores = os.path.join(PASTA_ALVO, 'Instaladores')
    
    if os.path.exists(pasta_instaladores):
        agora = time.time()
        limite_segundos = DIAS_RETENCAO * 86400 
        
        for arquivo in os.listdir(pasta_instaladores):
            caminho_completo = os.path.join(pasta_instaladores, arquivo)
            
            if os.path.isfile(caminho_completo):
                ultima_modificacao = os.path.getmtime(caminho_completo)
                
                if ultima_modificacao < (agora - limite_segundos):
                    try:
                        os.remove(caminho_completo)
                        criar_log(f" Instalador antigo expirado: {arquivo}")
                    except Exception as e:
                        criar_log(f"Erro ao limpar {arquivo}: {e}")

if __name__ == "__main__":
    print(f"Monitorando a pasta: {PASTA_ALVO}")
    print("Pressione CTRL+C para parar.")
    try:
        while True:
            organizar_pasta()
            verificar_limpeza()
            time.sleep(10)
    except KeyboardInterrupt:
        print("\nPrograma encerrado")