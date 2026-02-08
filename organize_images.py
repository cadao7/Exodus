import os
import shutil
from PIL import Image


def organize_and_convert_images():
    # Define directories
    base_dir = os.getcwd()
    feito_dir = os.path.join(base_dir, "FEITO")
    png_dir = os.path.join(base_dir, "PNG")

    # Create directories if they don't exist
    if not os.path.exists(feito_dir):
        os.makedirs(feito_dir)
        print(f"Criado diretório: {feito_dir}")

    if not os.path.exists(png_dir):
        os.makedirs(png_dir)
        print(f"Criado diretório: {png_dir}")

    # List all files in the directory
    files = os.listdir(base_dir)

    # Filter for AVIF files (case insensitive check)
    avif_files = [f for f in files if f.lower().endswith('.avif')]

    processed_count = 0

    for avif_file in avif_files:
        base_name = os.path.splitext(avif_file)[0]
        png_filename = base_name + ".png"
        
        avif_path = os.path.join(base_dir, avif_file)
        png_path = os.path.join(base_dir, png_filename)
        
        # Check if PNG already exists in the base directory
        # If not, convert AVIF to PNG
        if not os.path.exists(png_path):
            try:
                print(f"Convertendo {avif_file} para PNG...")
                with Image.open(avif_path) as img:
                    img.save(png_path, "PNG")
                print(f"Convertido: {avif_file} -> {png_filename}")
            except Exception as e:
                print(f"Erro ao converter {avif_file}: {e}")
                continue # Skip moving if conversion failed

        # Define destination paths
        avif_dst = os.path.join(feito_dir, avif_file)
        png_dst = os.path.join(png_dir, png_filename)

        try:
            # Move AVIF to FEITO
            # Handle potential overwrite in destination
            if os.path.exists(avif_dst):
                print(f"Aviso: {avif_file} já existe em FEITO/. Substituindo.")
                os.remove(avif_dst)
            shutil.move(avif_path, avif_dst)
            print(f"Movido: {avif_file} -> FEITO/")

            # Move PNG to PNG folder (the one we just created or found)
            if os.path.exists(png_dst):
                print(f"Aviso: {png_filename} já existe em PNG/. Substituindo.")
                os.remove(png_dst)
            shutil.move(png_path, png_dst)
            print(f"Movido: {png_filename} -> PNG/")
            
            processed_count += 1
        except Exception as e:
            print(f"Erro ao mover arquivos para {base_name}: {e}")

    print(f"\nProcessamento concluído. {processed_count} imagens processadas.")

if __name__ == "__main__":
    organize_and_convert_images()
