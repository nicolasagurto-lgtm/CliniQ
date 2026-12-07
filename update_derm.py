import json

path = "/Users/nico/.gemini/antigravity/brain/a9ce933a-1a93-4fab-9f99-78cfe868c220/scratch/tanda50/derm.json"
with open(path, "r", encoding="utf-8") as f:
    questions = json.load(f)

for q in questions:
    qid = q["id"]
    
    # 1. Correcciones clínicas MINSAL
    if qid == "cur_t50_derm_01":
        # tórax
        q["question"] = q["question"].replace("la mitad superior de la cara anterior del tórax", "toda la cara anterior del tórax")
        q["justification"] = q["justification"].replace("la mitad superior de la cara anterior del tórax", "toda la cara anterior del tórax")
        q["justification"] = q["justification"].replace(">=65 años", ">65 años")
        q["pearl"] = q["pearl"].replace(">=65 años", ">65 años")
    elif qid == "cur_t50_derm_09":
        q["subtopic"] = q["subtopic"].replace("Orientia tsutsugamushi", "Candidatus Orientia chiloensis")
        q["justification"] = q["justification"].replace("Orientia tsutsugamushi", "Candidatus Orientia chiloensis")
        # Ensure precision of confirmation by PCR in ISP
        if "ISP" not in q["justification"]:
            q["justification"] += " Confirmación por PCR en el ISP."
            
    # 2. Correcciones psicométricas
    if qid == "cur_t50_derm_20":
        # Replace D by plausible distractor in allopurinol user (e.g. DRESS syndrome or PEGA without severe mucosal erosion)
        for opt in q["options"]:
            if opt["id"] == "D":
                opt["text"] = "Síndrome DRESS incipiente con afectación cutánea difusa y eosinofilia, manteniendo el alopurinol"
    elif qid == "cur_t50_derm_13":
        for opt in q["options"]:
            if opt["id"] == "C":
                opt["text"] = "Trombocitopatía adquirida o púrpura simple con estudio de agregación plaquetaria normal"
    elif qid == "cur_t50_derm_09":
        for opt in q["options"]:
            if opt["id"] == "D":
                opt["text"] = "Iniciar doxiciclina empírica precoz y derivar en 24 horas"
            if opt["id"] == "E":
                opt["text"] = "Solicitar serología específica manteniendo observación sin doxiciclina inicial"
    elif qid == "cur_t50_derm_18":
        for opt in q["options"]:
            if opt["id"] == "D":
                opt["text"] = "Urticaria solar tratada solo con antihistamínicos H1 sin fotoprotección"
    elif qid == "cur_t50_derm_19":
        for opt in q["options"]:
            if opt["id"] == "B":
                opt["text"] = "Cambiar amoxicilina por cefadroxilo oral y advertir sobre alergia a betalactámicos"
            if opt["id"] == "E":
                opt["text"] = "Hospitalizar ante sospecha de síndrome DRESS incipiente con corticoides sistémicos"
    elif qid == "cur_t50_derm_10":
        for opt in q["options"]:
            if opt["id"] == "C":
                opt["text"] = "Realizar aseo prolijo y derivar para biopsia cutánea confirmatoria"
            if opt["id"] == "B":
                opt["text"] = "Derivar precozmente para biopsia cutánea confirmatoria y manejo especializado"
    elif qid == "cur_t50_derm_06":
        for opt in q["options"]:
            if opt["id"] == "A":
                opt["text"] = "Neumonía bacteriana grave tratada con ceftriaxona sin aciclovir"
            if opt["id"] == "C":
                opt["text"] = "Infarto agudo de miocardio asociado a tromboembolismo pulmonar gestacional"
    elif qid == "cur_t50_derm_11":
        for opt in q["options"]:
            if opt["id"] == "E":
                opt["text"] = opt["text"].replace("suspender la lactancia y ", "").replace("Suspender la lactancia y ", "")
    elif qid == "cur_t50_derm_07":
        for opt in q["options"]:
            if opt["id"] == "E":
                opt["text"] = opt["text"].replace("retiro ambulatorio", "manejo ambulatorio precoz")
    elif qid == "cur_t50_derm_05":
        for opt in q["options"]:
            if opt["id"] == "E":
                opt["text"] = opt["text"].replace("hasta costra completa", "hasta fase de costra completa")
    elif qid == "cur_t50_derm_17":
        for opt in q["options"]:
            if opt["id"] == "E":
                opt["text"] = opt["text"].replace("solo en", "").replace("solo ", "")

    # Clean parentheses and balance length in options (Steps 3 & 4)
    # Remove explanatory parentheses from options
    import re
    for opt in q["options"]:
        # remove parentheses like (...)
        opt["text"] = re.sub(r'\s*\([^)]*\)', '', opt["text"]).strip()

with open(path, "w", encoding="utf-8") as f:
    json.dump(questions, f, ensure_ascii=False, indent=2)

print("Updated successfully.")
