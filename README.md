# Sistema Exodus

O **Sistema Exodus** é um conjunto de scripts Python projetado para automatizar o processamento, organização e renomeação de imagens.

## Funcionalidades

1.  **Organizar e Converter**:
    *   Verifica pares de imagens (ex: `IMAGEM.AVIF` e `IMAGEM.PNG`).
    *   Converte arquivos `.avif` para `.png` se necessário.
    *   Move os arquivos originais `.avif` para a pasta `FEITO`.
    *   Move os arquivos `.png` para a pasta `PNG`.

2.  **Recortar Rodapé (Crop)**:
    *   Remove automaticamente os últimos 160 pixels de altura de todas as imagens na pasta `PNG`.
    *   Isso é usado para remover barras de rodapé indesejadas (ex: "VectorStock").

3.  **Renomear (Tradução)**:
    *   Renomeia os arquivos de inglês para português.
    *   Remove sufixos como `-vector-id`.
    *   Exemplo: `adam-and-eve.png` -> `adao-e-eva.png`.

## Como Usar

### Pré-requisitos

Certifique-se de ter o Python instalado. Em seguida, instale as bibliotecas necessárias:

```bash
pip install Pillow pillow-avif-plugin
```

### Executando o Sistema

Para executar todo o processo de uma vez (Recomendado):

```bash
python exodus.py
```

Isso executará as 3 etapas em sequência.

### Executando Etapas Individualmente

Se preferir, você pode rodar cada script separadamente:

1.  **Organizar e Converter**:
    ```bash
    python organize_images.py
    ```

2.  **Recortar Rodapé**:
    ```bash
    python crop_images.py
    ```

3.  **Renomear**:
    ```bash
    python rename_images.py
    ```

> **Aviso**: O script de renomeação (`rename_images.py`) contém um mapeamento específico de nomes. Se você tiver novas imagens com nomes diferentes, precisará atualizar o dicionário de traduções dentro do script.
