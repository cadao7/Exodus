import os

def rename_images():
    base_dir = r"c:\Users\cadao\Downloads\Nova pasta\PNG"
    
    # Mapping of English slug to Portuguese slug
    # Original format: slug-vector-id.png
    # Target format: portuguese-slug.png
    
    translations = {
        "adam-and-eve-offering-apple": "adao-e-eva-oferecendo-maca",
        "adam-and-eve-temptation": "tentacao-de-adao-e-eva",
        "angel-appears-at-jesus-tomb": "anjo-aparece-no-tumulo-de-jesus",
        "biblical-silhouette-simeon-holding-baby-jesus": "silhueta-biblica-simeao-segurando-menino-jesus",
        "biblical-silhouette-wotc-01-pontius-pilate-wash": "silhueta-biblica-poncio-pilatos-lavando-maos",
        "david-and-goliath-biblical-scene": "david-e-golias-cenario-biblico",
        "gods-promise-to-abraham": "promessa-de-deus-a-abraao",
        "jesus-accepts-the-cross-way-of-the-cross": "jesus-aceita-a-cruz-via-sacra",
        "jesus-and-caesars-coin": "jesus-e-a-moeda-de-cesar",
        "jesus-and-the-samaritan-woman": "jesus-e-a-mulher-samaritana",
        "jesus-as-a-shepherd-biblical-artwork": "jesus-como-pastor-arte-biblica",
        "jesus-ascension-to-heaven": "ascensao-de-jesus-ao-ceu",
        "jesus-baptism-by-john-the-baptist": "batismo-de-jesus-por-joao-batista",
        "jesus-calms-the-storm-at-sea": "jesus-acalma-a-tempestade-no-mar",
        "jesus-carrying-the-cross": "jesus-carregando-a-cruz",
        "jesus-cleanses-the-temple": "jesus-purifica-o-templo",
        "jesus-enters-jerusalem": "jesus-entra-em-jerusalem",
        "jesus-heals-a-bleeding-woman": "jesus-cura-uma-mulher-com-hemorragia",
        "jesus-heals-a-leper": "jesus-cura-um-leproso",
        "jesus-in-gethsemane-garden": "jesus-no-jardim-do-getsemani",
        "jesus-in-gethsemane": "jesus-no-getsemani",
        "jesus-in-the-empty-tomb": "jesus-no-tumulo-vazio",
        "jesus-on-a-hill-faith-and-guidance": "jesus-na-colina-fe-e-orientacao",
        "jesus-raising-lazarus": "jesus-ressuscita-lazaro",
        "jesus-reading-isaiah-scroll": "jesus-lendo-o-rolo-de-isaias",
        "jesus-stripped-10th-station-of-the-cross": "jesus-despojado-10a-estacao-via-sacra",
        "jesus-taken-from-the-cross-13th-station": "jesus-retirado-da-cruz-13a-estacao",
        "jesus-teaches-in-the-temple": "jesus-ensina-no-templo",
        "jesus-teaching-his-followers": "jesus-ensinando-seus-seguidores",
        "jesus-tempted-by-satan-in-the-wilderness": "jesus-tentado-por-satanas-no-deserto",
        "jesus-transforms-water-into-wine": "jesus-transforma-agua-em-vinho",
        "jesus-walking-on-the-sea": "jesus-andando-sobre-o-mar",
        "jesus-walking-on-water-biblical-scene": "jesus-andando-sobre-as-aguas-cena-biblica",
        "jesus-washing-apostles-feet-maundy-thursday": "jesus-lavando-os-pes-dos-apostolos-quinta-feira-santa",
        "jesuss-palm-sunday-entry": "entrada-de-jesus-no-domingo-de-ramos",
        "jochebed-placing-moses-in-the-nile": "joquebede-colocando-moises-no-nilo",
        "judas-kiss-in-gethsemane": "beijo-de-judas-no-getsemani",
        "man-ascending-to-heaven": "homem-subindo-ao-ceu",
        "mary-holding-baby-jesus-nativity-scene": "maria-segurando-menino-jesus-presepio",
        "moses-parting-the-red-sea": "moises-abrindo-o-mar-vermelho",
        "moses-receiving-the-ten-commandments": "moises-recebendo-os-dez-mandamentos",
        "moses-receiving-the-ten-tablets": "moises-recebendo-as-tabuas-da-lei",
        "noahs-ark-and-the-great-flood": "arca-de-noe-e-o-grande-diluvio",
        "noahs-ark-before-the-flood": "arca-de-noe-antes-do-diluvio",
        "passover-door-marking": "marcacao-da-porta-na-pascoa",
        "pilate-condemns-jesus": "pilatos-condena-jesus",
        "religion-silhouette-jesus-welcome-christian": "silhueta-religiosa-jesus-boas-vindas-cristas",
        "resurrection-of-jesus-christ": "ressureicao-de-jesus-cristo",
        "samson-pushing-temple-pillars": "sansao-empurrando-os-pilares-do-templo",
        "the-last-supper-jesus-and-apostles": "a-ultima-ceia-jesus-e-apostolos",
        "thomas-touches-jesus-hand": "tome-toca-a-mao-de-jesus",
        "wise-men-journey-to-bethlehem": "jornada-dos-reis-magos-a-belem",
        "zacchaeus-sees-jesus": "zaqueu-ve-jesus"
    }

    files = os.listdir(base_dir)
    count = 0
    
    print("Iniciando renomeação...")
    
    for filename in files:
        if not filename.endswith(".png"):
            continue
            
        # Extract the slug part: remove -vector-number.png
        # We can look for the pattern "-vector-" and take everything before it
        if "-vector-" in filename:
            parts = filename.split("-vector-")
            slug = parts[0]
            
            if slug in translations:
                new_slug = translations[slug]
                new_filename = f"{new_slug}.png"
                
                old_path = os.path.join(base_dir, filename)
                new_path = os.path.join(base_dir, new_filename)
                
                try:
                    os.rename(old_path, new_path)
                    print(f"Renomeado: {filename} -> {new_filename}")
                    count += 1
                except Exception as e:
                    print(f"Erro ao renomear {filename}: {e}")
            else:
                print(f"Tradução não encontrada para: {slug}")
        else:
            print(f"Padrão '-vector-' não encontrado em: {filename}")

    print(f"\nConcluído. {count} imagens renomeadas.")

if __name__ == "__main__":
    rename_images()
