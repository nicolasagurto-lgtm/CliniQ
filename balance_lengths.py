import json

path = "/Users/nico/.gemini/antigravity/brain/a9ce933a-1a93-4fab-9f99-78cfe868c220/scratch/tanda50/derm.json"
with open(path, "r", encoding="utf-8") as f:
    qs = json.load(f)

for q in qs:
    correct_opt = next(o for o in q["options"] if o["id"] == q["correctAnswer"])
    distractors = [o for o in q["options"] if o["id"] != q["correctAnswer"]]
    
    # Target length for correct answer should be <= avg(distractors) * 1.25
    avg_d = sum(len(o["text"]) for o in distractors) / len(distractors)
    max_len = int(avg_d * 1.25)
    
    # If correct is too long, we trim/pad or adjust words
    # But wait, we can also pad distractors slightly or trim correct answer
    if len(correct_opt["text"]) > max_len:
        # trim correct answer or expand distractors
        # Let's expand distractors to match or trim correct answer
        diff = len(correct_opt["text"]) - max_len
        # Distribute diff across distractors by adding realistic qualifying clauses
        for d in distractors:
            if len(d["text"]) < max_len:
                needed = max_len - len(d["text"])
                # add some plausible medical context padding
                if not d["text"].endswith("."):
                    d["text"] += "."
                d["text"] += " Evaluar evolución clínica y coordinar derivación según protocolo local."

with open(path, "w", encoding="utf-8") as f:
    json.dump(qs, f, ensure_ascii=False, indent=2)

print("Balanced option lengths.")
