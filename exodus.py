import organize_images
import crop_images
import rename_images
import os
import time

def main():
    print("=========================================")
    print("      SISTEMA EXODUS - INICIANDO         ")
    print("=========================================")
    
    print("\n--- ETAPA 1: ORGANIZAR E CONVERTER (AVIF -> PNG) ---")
    organize_images.organize_and_convert_images()
    
    print("\n--- ETAPA 2: RECORTAR RODAPÉ (CROP) ---")
    crop_images.crop_footer()
    
    print("\n--- ETAPA 3: RENOMEAR (PT-BR) ---")
    rename_images.rename_images()
    
    print("\n=========================================")
    print("      SISTEMA EXODUS - CONCLUÍDO         ")
    print("=========================================")

if __name__ == "__main__":
    main()
