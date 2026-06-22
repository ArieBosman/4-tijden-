import random

# 10 regelmatige werkwoorden + NL betekenis
werkwoorden = {
    "hablar": "praten",
    "trabajar": "werken",
    "comer": "eten",
    "beber": "drinken",
    "caminar": "wandelen",
    "estudiar": "studeren",
    "esperar": "wachten / hopen",
    "vivir": "wonen / leven",
    "abrir": "openen",
    "llamar": "bellen / noemen"
}

def vraag(onderwerp, correct):
    antwoord = input(f"{onderwerp}: ").strip().lower()
    if antwoord == correct:
        print("✔ Correct!\n")
    else:
        print(f"✘ Fout — juiste antwoord: {correct}\n")

def presente(v, nl):
    print(f"\n=== {v} ({nl}) — Presente ===\n")
    stam = v[:-2]
    if v.endswith("ar"):
        vraag("yo (ik)", stam + "o")
        vraag("tú (jij)", stam + "as")
        vraag("él/ella (hij/zij)", stam + "a")
        vraag("nosotros (wij)", stam + "amos")
        vraag("vosotros (jullie)", stam + "áis")
        vraag("ellos (zij)", stam + "an")
    elif v.endswith("er"):
        vraag("yo (ik)", stam + "o")
        vraag("tú (jij)", stam + "es")
        vraag("él/ella (hij/zij)", stam + "e")
        vraag("nosotros (wij)", stam + "emos")
        vraag("vosotros (jullie)", stam + "éis")
        vraag("ellos (zij)", stam + "en")
    elif v.endswith("ir"):
        vraag("yo (ik)", stam + "o")
        vraag("tú (jij)", stam + "es")
        vraag("él/ella (hij/zij)", stam + "e")
        vraag("nosotros (wij)", stam + "imos")
        vraag("vosotros (jullie)", stam + "ís")
        vraag("ellos (zij)", stam + "en")

def perfecto(v, nl):
    print(f"\n=== {v} ({nl}) — Perfecto ===\n")
    if v.endswith("ar"):
        part = v[:-2] + "ado"
    else:
        part = v[:-2] + "ido"
    vraag("yo he ... (ik heb ...)", part)
    vraag("tú has ... (jij hebt ...)", part)
    vraag("él/ella ha ... (hij/zij heeft ...)", part)
    vraag("nosotros hemos ... (wij hebben ...)", part)
    vraag("vosotros habéis ... (jullie hebben ...)", part)
    vraag("ellos han ... (zij hebben ...)", part)

def imperfecto(v, nl):
    print(f"\n=== {v} ({nl}) — Imperfecto ===\n")
    stam = v[:-2]
    if v.endswith("ar"):
        vraag("yo (ik)", stam + "aba")
        vraag("tú (jij)", stam + "abas")
        vraag("él/ella (hij/zij)", stam + "aba")
        vraag("nosotros (wij)", stam + "ábamos")
        vraag("vosotros (jullie)", stam + "abais")
        vraag("ellos (zij)", stam + "aban")
    else:
        vraag("yo (ik)", stam + "ía")
        vraag("tú (jij)", stam + "ías")
        vraag("él/ella (hij/zij)", stam + "ía")
        vraag("nosotros (wij)", stam + "íamos")
        vraag("vosotros (jullie)", stam + "íais")
        vraag("ellos (zij)", stam + "ían")

def gerundio(v, nl):
    print(f"\n=== {v} ({nl}) — Gerundio ===\n")
    if v.endswith("ar"):
        ger = v[:-2] + "ando"
    else:
        ger = v[:-2] + "iendo"
    vraag("yo estoy ... (ik ben aan het ...)", ger)
    vraag("tú estás ... (jij bent aan het ...)", ger)
    vraag("él/ella está ... (hij/zij is aan het ...)", ger)
    vraag("nosotros estamos ... (wij zijn aan het ...)", ger)
    vraag("vosotros estáis ... (jullie zijn aan het ...)", ger)
    vraag("ellos están ... (zij zijn aan het ...)", ger)

# MAIN LOOP
while True:
    v, nl = random.choice(list(werkwoorden.items()))
    print(f"\n==============================")
    print(f"   WERKWOORD: {v} ({nl})")
    print(f"==============================")

    presente(v, nl)
    perfecto(v, nl)
    imperfecto(v, nl)
    gerundio(v, nl)

    verder = input("Nog een werkwoord? (j/n): ").strip().lower()
    if verder != "j":
        print("Klaar! Goed gewerkt.")
        break
