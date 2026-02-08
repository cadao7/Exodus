from PIL import Image
import os

def crop_footer():
    # Define directory
    base_dir = os.getcwd()
    png_dir = os.path.join(base_dir, "PNG")
    
    # Image extension to look for
    ext = ".png"
    
    # Bottom margin to crop (height of the black bar)
    crop_height = 160
    
    if not os.path.exists(png_dir):
        print(f"Diretório não encontrado: {png_dir}")
        return

    files = [f for f in os.listdir(png_dir) if f.endswith(ext)]
    
    processed_count = 0
    
    for filename in files:
        file_path = os.path.join(png_dir, filename)
        
        try:
            with Image.open(file_path) as img:
                width, height = img.size
                
                # Calculate new height
                new_height = height - crop_height
                
                if new_height > 0:
                    # Define crop box (left, upper, right, lower)
                    box = (0, 0, width, new_height)
                    
                    cropped_img = img.crop(box)
                    
                    # Overwrite the original file
                    cropped_img.save(file_path)
                    print(f"Recortado: {filename} (Nova altura: {new_height})")
                    processed_count += 1
                else:
                    print(f"Ignorado {filename}: Imagem muito pequena para corte (Altura: {height})")
                    
        except Exception as e:
            print(f"Erro ao processar {filename}: {e}")

    print(f"\nConcluído. {processed_count} imagens recortadas.")

if __name__ == "__main__":
    crop_footer()
