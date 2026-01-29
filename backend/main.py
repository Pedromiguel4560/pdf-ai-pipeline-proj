import sys
from pathlib import Path
import fitz # este é o pymupdf

# Converte cada página de um PDF em imagens PNG
def pdf_to_images(pdf_path_str : str, output_dir_str: str | None = None) -> None:
    
    # Verifica se o PDF existe
    pdf_path = Path(pdf_path_str)

    # Levanta erro se o ficheiro nao existir
    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF não encontrado: {pdf_path}")
    
    # Se não passares output_dir, cria pasta com o mesmo nome do PDF (sem .pdf)
    # Ex: documento.pdf -> documento/
    if output_dir_str is None:
        output_dir = pdf_path.withsuffix("")
    # Se passar output_dir, usa esse
    else:
        output_dir = Path(output_dir_str)
    
    # Cria a pasta de output se não existir
    output_dir.mkdir(parents=True, exist_ok=True)

    # Abre o PDF
    doc = fitz.open(pdf_path)

    # Itera por cada pagina e guarda como PNG
    for page_index in range(len(doc)):
        # Pega na pagina
        page = doc[page_index]

        # Renderiza a página como imagem
        pix = page.get_pixmap()  # render da página

        # Define o caminho do ficheiro de saída
        img_path = output_dir / f"page_{page_index + 1:03}.png"

        # Salva a imagem
        pix.save(img_path)
        print(f"✔ Guardado: {img_path}")

# Exemplo de uso
if __name__ == "__main__":
    # Verifica argumentos da linha de comando
    if len(sys.argv) < 2:
        # Se não houver argumentos suficientes, mostra uso e sai
        print("Uso: python main.py caminho/do/ficheiro.pdf")
        sys.exit(1)

    # Pega o caminho do PDF do primeiro argumento
    pdf_path_arg = sys.argv[1]

    # Se quiseres no futuro: output_dir_arg = sys.argv[2] se existir
    pdf_to_images(pdf_path_arg) # Converte o PDF para imagens PNG