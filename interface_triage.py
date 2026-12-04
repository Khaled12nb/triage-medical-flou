import tkinter as tk
from tkinter import ttk, messagebox

import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


# ==================================================
# 1. VARIABLES FLOUES D'ENTREE
# ==================================================

temperature = ctrl.Antecedent(np.arange(35, 42.1, 0.1), 'temperature')
temperature['Hypothermie'] = fuzz.trapmf(temperature.universe, [35, 35, 35.5, 36])
temperature['Normale'] = fuzz.trapmf(temperature.universe, [35.5, 36, 37.5, 38])
temperature['Fievre'] = fuzz.trapmf(temperature.universe, [37.5, 38, 39, 40])
temperature['Hyperthermie'] = fuzz.trapmf(temperature.universe, [39, 40, 42, 42])

Freq_cardiaque = ctrl.Antecedent(np.arange(40, 181, 1), 'Freq_cardiaque')
Freq_cardiaque['Bradycardie'] = fuzz.trapmf(Freq_cardiaque.universe, [40, 40, 50, 60])
Freq_cardiaque['Normale'] = fuzz.trapmf(Freq_cardiaque.universe, [55, 60, 90, 100])
Freq_cardiaque['Tachycardie'] = fuzz.trapmf(Freq_cardiaque.universe, [90, 110, 180, 180])

Tension_systolique = ctrl.Antecedent(np.arange(60, 201, 1), 'Tension_systolique')
Tension_systolique['Hypotension'] = fuzz.trapmf(Tension_systolique.universe, [60, 60, 80, 90])
Tension_systolique['Normale'] = fuzz.trapmf(Tension_systolique.universe, [85, 95, 120, 130])
Tension_systolique['Hypertension'] = fuzz.trapmf(Tension_systolique.universe, [120, 140, 200, 200])

Saturation_en_oxygene = ctrl.Antecedent(np.arange(50, 101, 1), 'Saturation_en_oxygene')
Saturation_en_oxygene['Critique'] = fuzz.trapmf(Saturation_en_oxygene.universe, [50, 50, 75, 85])
Saturation_en_oxygene['Basse'] = fuzz.trapmf(Saturation_en_oxygene.universe, [80, 85, 90, 94])
Saturation_en_oxygene['Normale'] = fuzz.trapmf(Saturation_en_oxygene.universe, [90, 95, 100, 100])

Frequence_respiratoire = ctrl.Antecedent(np.arange(5, 41, 1), 'Frequence_respiratoire')
Frequence_respiratoire['Bradypnee'] = fuzz.trapmf(Frequence_respiratoire.universe, [5, 5, 8, 10])
Frequence_respiratoire['Normale'] = fuzz.trapmf(Frequence_respiratoire.universe, [10, 12, 18, 22])
Frequence_respiratoire['Tachypnee'] = fuzz.trapmf(Frequence_respiratoire.universe, [20, 25, 40, 40])

douleur = ctrl.Antecedent(np.arange(0, 10.1, 0.1), 'douleur')
douleur['Legere'] = fuzz.trapmf(douleur.universe, [0, 0, 2, 4])
douleur['Moderee'] = fuzz.trapmf(douleur.universe, [3, 4, 6, 7])
douleur['Intense'] = fuzz.trapmf(douleur.universe, [6, 8, 10, 10])

glasgow = ctrl.Antecedent(np.arange(3, 16, 1), 'glasgow')
glasgow['Coma'] = fuzz.trapmf(glasgow.universe, [3, 3, 5, 7])
glasgow['Alteree'] = fuzz.trapmf(glasgow.universe, [6, 7, 12, 14])
glasgow['Normale'] = fuzz.trapmf(glasgow.universe, [12, 14, 15, 15])

age = ctrl.Antecedent(np.arange(0, 100, 1), 'age')
age['Enfant'] = fuzz.trapmf(age.universe, [0, 0, 12, 18])
age['Adulte'] = fuzz.trapmf(age.universe, [15, 18, 60, 65])
age['Agee'] = fuzz.trapmf(age.universe, [60, 65, 100, 100])


# ==================================================
# 2. VARIABLE FLOUE DE SORTIE
# ==================================================

gravite = ctrl.Consequent(np.arange(0, 101, 1), 'gravite')
gravite['Faible'] = fuzz.trapmf(gravite.universe, [0, 0, 15, 30])
gravite['Moderee'] = fuzz.trapmf(gravite.universe, [20, 30, 45, 60])
gravite['Elevee'] = fuzz.trapmf(gravite.universe, [50, 60, 75, 85])
gravite['Critique'] = fuzz.trapmf(gravite.universe, [75, 85, 100, 100])


# ==================================================
# 3. BASE DE 30 REGLES MAMDANI
# ==================================================

# ---- Critique ----
Regle1 = ctrl.Rule(glasgow['Coma'], gravite['Critique'])
Regle2 = ctrl.Rule(Saturation_en_oxygene['Critique'], gravite['Critique'])
Regle3 = ctrl.Rule(Tension_systolique['Hypotension'] & Frequence_respiratoire['Bradypnee'], gravite['Critique'])
Regle4 = ctrl.Rule(Freq_cardiaque['Tachycardie'] & Tension_systolique['Hypotension'], gravite['Critique'])
Regle5 = ctrl.Rule(glasgow['Alteree'] & Tension_systolique['Hypotension'], gravite['Critique'])
Regle6 = ctrl.Rule(glasgow['Alteree'] & Saturation_en_oxygene['Basse'], gravite['Critique'])
Regle7 = ctrl.Rule(temperature['Hyperthermie'] & Tension_systolique['Hypotension'], gravite['Critique'])
Regle8 = ctrl.Rule(age['Agee'] & Saturation_en_oxygene['Basse'] & Frequence_respiratoire['Tachypnee'], gravite['Critique'])
Regle9 = ctrl.Rule(age['Enfant'] & temperature['Hyperthermie'] & Freq_cardiaque['Tachycardie'], gravite['Critique'])

# ---- Elevee ----
Regle10 = ctrl.Rule(temperature['Hyperthermie'], gravite['Elevee'])
Regle11 = ctrl.Rule(Saturation_en_oxygene['Basse'] & Frequence_respiratoire['Tachypnee'], gravite['Elevee'])
Regle12 = ctrl.Rule(Freq_cardiaque['Tachycardie'] & Frequence_respiratoire['Tachypnee'], gravite['Elevee'])
Regle13 = ctrl.Rule(Tension_systolique['Hypotension'], gravite['Elevee'])
Regle14 = ctrl.Rule(glasgow['Alteree'], gravite['Elevee'])
Regle15 = ctrl.Rule(temperature['Hypothermie'], gravite['Elevee'])
Regle16 = ctrl.Rule(douleur['Intense'] & Freq_cardiaque['Tachycardie'], gravite['Elevee'])
Regle17 = ctrl.Rule(age['Agee'] & temperature['Fievre'], gravite['Elevee'])
Regle18 = ctrl.Rule(age['Agee'] & temperature['Hypothermie'], gravite['Elevee'])
Regle19 = ctrl.Rule(age['Agee'] & Saturation_en_oxygene['Basse'], gravite['Elevee'])
Regle20 = ctrl.Rule(age['Enfant'] & temperature['Fievre'] & Freq_cardiaque['Tachycardie'], gravite['Elevee'])
Regle21 = ctrl.Rule(Tension_systolique['Hypertension'] & glasgow['Alteree'], gravite['Elevee'])
Regle22 = ctrl.Rule(Tension_systolique['Hypotension'] & Frequence_respiratoire['Tachypnee'], gravite['Elevee'])

# ---- Moderee ----
Regle23 = ctrl.Rule(temperature['Fievre'], gravite['Moderee'])
Regle24 = ctrl.Rule(Freq_cardiaque['Tachycardie'], gravite['Moderee'])
Regle25 = ctrl.Rule(Tension_systolique['Hypertension'], gravite['Moderee'])
Regle26 = ctrl.Rule(douleur['Moderee'] | douleur['Intense'], gravite['Moderee'])
Regle27 = ctrl.Rule(Frequence_respiratoire['Tachypnee'], gravite['Moderee'])
Regle28 = ctrl.Rule(Saturation_en_oxygene['Basse'], gravite['Moderee'])
Regle29 = ctrl.Rule(
    temperature['Normale'] & Saturation_en_oxygene['Normale'] &
    glasgow['Normale'] & Freq_cardiaque['Normale'] &
    Frequence_respiratoire['Normale'] & Tension_systolique['Normale'],
    gravite['Faible']
)
Regle30 = ctrl.Rule(
    douleur['Legere'] & temperature['Normale'] &
    Freq_cardiaque['Normale'] & Saturation_en_oxygene['Normale'] &
    glasgow['Normale'] & Tension_systolique['Normale'] &
    Frequence_respiratoire['Normale'],
    gravite['Faible']
)

Regles = [
    Regle1, Regle2, Regle3, Regle4, Regle5, Regle6, Regle7, Regle8,
    Regle9, Regle10, Regle11, Regle12, Regle13, Regle14, Regle15,
    Regle16, Regle17, Regle18, Regle19, Regle20, Regle21, Regle22,
    Regle23, Regle24, Regle25, Regle26, Regle27, Regle28, Regle29, Regle30
]

sys = ctrl.ControlSystem(Regles)


# ==================================================
# 4. CONFIGURATION DE L'INTERFACE
# ==================================================

COULEURS_NIVEAUX = {
    'Faible': "#2E9E5B",
    'Modérée': "#E0A800",
    'Élevée': "#F07C1F",
    'Critique': "#D62839",
}
TERMES_SORTIE = [('Faible', 'Faible'), ('Moderee', 'Modérée'),
                 ('Elevee', 'Élevée'), ('Critique', 'Critique')]

BLEU = "#17365D"
FOND = "#EEF2F7"
BLANC = "#FFFFFF"
BORDURE = "#C9D3E0"

# (clé, libellé, unité, (min, max), valeur par défaut, variable floue)
CHAMPS = [
    ('temperature', "Température", "°C", (35, 42), "37", temperature),
    ('Freq_cardiaque', "Fréquence cardiaque", "bpm", (40, 180), "75", Freq_cardiaque),
    ('Tension_systolique', "Tension systolique", "mmHg", (60, 200), "115", Tension_systolique),
    ('Saturation_en_oxygene', "Saturation en O₂", "%", (50, 100), "98", Saturation_en_oxygene),
    ('Frequence_respiratoire', "Fréquence respiratoire", "cycles/min", (5, 40), "16", Frequence_respiratoire),
    ('douleur', "Douleur", "/10", (0, 10), "2", douleur),
    ('glasgow', "Score de Glasgow", "3 à 15", (3, 15), "15", glasgow),
    ('age', "Âge", "ans", (0, 99), "30", age),
]

PATIENTS_TYPES = {
    "Patient sain":   [37, 75, 115, 98, 16, 2, 15, 30],
    "Fièvre simple":  [38.5, 95, 120, 97, 18, 3, 15, 30],
    "Âgé hypotherme": [35.2, 60, 105, 94, 14, 2, 14, 78],
    "Choc":           [37, 130, 70, 92, 26, 6, 13, 50],
    "Coma":           [36.5, 70, 110, 95, 14, 1, 4, 45],
}

# Widgets créés dans lancer_interface()
champs = {}
jauge = etiquette_score = etiquette_niveau = None
fig_sortie = canvas_sortie = fig_entrees = canvas_entrees = None


# ==================================================
# 5. MOTEUR ET VALIDATION
# ==================================================

def valider_donnees(textes):
    """
    textes : dict clé -> texte saisi.
    Retourne (donnees_float, None) ou lève ValueError(message, clé_du_champ).
    """
    donnees = {}
    for cle, nom, unite, (mini, maxi), _, _ in CHAMPS:
        texte = str(textes.get(cle, "")).strip().replace(",", ".")
        if texte == "":
            raise ChampInvalide(cle, f"Le champ « {nom} » est vide.")
        try:
            valeur = float(texte)
        except ValueError:
            raise ChampInvalide(cle, f"« {nom} » doit être un nombre (reçu : {texte}).")
        if not mini <= valeur <= maxi:
            raise ChampInvalide(cle, f"« {nom} » doit être entre {mini} et {maxi} {unite}.")
        donnees[cle] = valeur
    return donnees


class ChampInvalide(ValueError):
    def __init__(self, cle, message):
        super().__init__(message)
        self.cle = cle


def niveau_dominant(score):
    appartenances = {
        libelle: fuzz.interp_membership(gravite.universe, gravite[terme].mf, score)
        for terme, libelle in TERMES_SORTIE
    }
    return max(appartenances, key=appartenances.get)


def evaluer(donnees):
    """Exécute l'inférence de Mamdani. Retourne (score, niveau)."""
    simulation = ctrl.ControlSystemSimulation(sys)  # nouvelle simulation à chaque calcul
    for cle, valeur in donnees.items():
        simulation.input[cle] = valeur
    simulation.compute()
    score = simulation.output['gravite']
    return score, niveau_dominant(score)


# ==================================================
# 6. VISUALISATIONS
# ==================================================

def dessiner_sortie(score, niveau):
    fig_sortie.clear()
    ax = fig_sortie.add_subplot(111)
    for terme, libelle in TERMES_SORTIE:
        mf = gravite[terme].mf
        couleur = COULEURS_NIVEAUX[libelle]
        ax.plot(gravite.universe, mf, color=couleur, lw=2, label=libelle)
        ax.fill_between(gravite.universe, mf, alpha=0.15, color=couleur)
    ax.axvline(score, color="black", lw=2.5)
    ax.annotate(f"{score:.1f}", xy=(score, 1.04), ha="center",
                fontsize=11, fontweight="bold")
    ax.set_ylim(0, 1.15)
    ax.set_xlim(0, 100)
    ax.set_xlabel("Gravité (0-100)")
    ax.set_ylabel("Degré d'appartenance")
    ax.set_title(f"Ensemble de sortie : niveau {niveau}", fontweight="bold")
    ax.legend(loc="upper center", ncol=4, fontsize=9, frameon=False,
              bbox_to_anchor=(0.5, -0.15))
    ax.grid(alpha=0.25)
    fig_sortie.tight_layout()
    canvas_sortie.draw()


def dessiner_entrees(donnees):
    fig_entrees.clear()
    for i, (cle, nom, unite, _, _, variable) in enumerate(CHAMPS):
        ax = fig_entrees.add_subplot(2, 4, i + 1)
        for terme in variable.terms:
            ax.plot(variable.universe, variable[terme].mf, lw=1.6, label=terme)
        ax.axvline(donnees[cle], color="black", ls="--", lw=1.8)
        ax.set_title(f"{nom} ({unite})", fontsize=9, fontweight="bold")
        ax.tick_params(labelsize=7)
        ax.set_ylim(0, 1.1)
        ax.legend(fontsize=6, loc="upper right", frameon=False)
        ax.grid(alpha=0.2)
    fig_entrees.tight_layout()
    canvas_entrees.draw()


def dessiner_jauge(score):
    jauge.delete("all")
    largeur, hauteur = 440, 22
    x0, y0 = 10, 14
    segments = [("Faible", 0, 25), ("Modérée", 25, 50), ("Élevée", 50, 75), ("Critique", 75, 100)]
    for libelle, debut, fin in segments:
        jauge.create_rectangle(x0 + debut / 100 * largeur, y0,
                               x0 + fin / 100 * largeur, y0 + hauteur,
                               fill=COULEURS_NIVEAUX[libelle], outline="")
    x = x0 + score / 100 * largeur
    jauge.create_polygon(x - 7, 2, x + 7, 2, x, 14, fill="black")
    jauge.create_line(x, 14, x, y0 + hauteur + 4, fill="black", width=2)


# ==================================================
# 7. ACTIONS DE L'INTERFACE
# ==================================================

def calculer_gravite(_evenement=None):
    for entree in champs.values():
        entree.config(highlightbackground=BORDURE, highlightcolor=BLEU)
    try:
        donnees = valider_donnees({cle: e.get() for cle, e in champs.items()})
        score, niveau = evaluer(donnees)

        etiquette_score.config(text=f"{score:.1f} / 100", fg=BLEU)
        etiquette_niveau.config(text=f"Niveau : {niveau.upper()}",
                                bg=COULEURS_NIVEAUX[niveau])
        dessiner_jauge(score)
        dessiner_sortie(score, niveau)
        dessiner_entrees(donnees)

    except ChampInvalide as erreur:
        champs[erreur.cle].config(highlightbackground="#D62839", highlightcolor="#D62839")
        champs[erreur.cle].focus_set()
        messagebox.showerror("Erreur de saisie", str(erreur))
    except Exception as erreur:
        messagebox.showerror("Erreur de calcul",
                             f"Impossible de calculer le résultat.\n{erreur}")


def charger_patient(nom):
    for (cle, *_), valeur in zip(CHAMPS, PATIENTS_TYPES[nom]):
        champs[cle].delete(0, tk.END)
        champs[cle].insert(0, str(valeur))
    calculer_gravite()


def reinitialiser():
    for cle, _, _, _, defaut, _ in CHAMPS:
        champs[cle].delete(0, tk.END)
        champs[cle].insert(0, defaut)
        champs[cle].config(highlightbackground=BORDURE)
    etiquette_score.config(text="—")
    etiquette_niveau.config(text="Niveau : —", bg="#8A94A6")
    jauge.delete("all")
    fig_sortie.clear()
    canvas_sortie.draw()
    fig_entrees.clear()
    canvas_entrees.draw()


# ==================================================
# 8. CONSTRUCTION DE L'INTERFACE TKINTER
# ==================================================

def lancer_interface():
    global jauge, etiquette_score, etiquette_niveau
    global fig_sortie, canvas_sortie, fig_entrees, canvas_entrees

    fenetre = tk.Tk()
    fenetre.title("Système de triage médical flou")
    fenetre.geometry("1280x760")
    fenetre.minsize(1100, 680)
    fenetre.configure(bg=FOND)

    style = ttk.Style()
    style.theme_use("clam")
    style.configure("TNotebook", background=FOND, borderwidth=0)
    style.configure("TNotebook.Tab", padding=(16, 8), font=("Arial", 10, "bold"))
    style.map("TNotebook.Tab", background=[("selected", BLANC)])

    # --- En-tête ---
    entete = tk.Frame(fenetre, bg=BLEU)
    entete.pack(fill="x")
    tk.Label(entete, text="Système de triage médical flou", font=("Arial", 18, "bold"),
             bg=BLEU, fg="white").pack(side="left", padx=20, pady=12)
    tk.Label(entete, text="Logique floue de Mamdani  •  8 entrées  •  30 règles",
             font=("Arial", 10), bg=BLEU, fg="#BFD0E6").pack(side="right", padx=20)

    corps = tk.Frame(fenetre, bg=FOND)
    corps.pack(fill="both", expand=True, padx=15, pady=12)

    # --- Colonne gauche : formulaire ---
    gauche = tk.Frame(corps, bg=BLANC, highlightbackground=BORDURE, highlightthickness=1)
    gauche.pack(side="left", fill="y", padx=(0, 12))

    tk.Label(gauche, text="Paramètres du patient", font=("Arial", 13, "bold"),
             bg=BLANC, fg=BLEU).grid(row=0, column=0, columnspan=3,
                                     padx=15, pady=(14, 8), sticky="w")

    for i, (cle, nom, unite, (mini, maxi), defaut, _) in enumerate(CHAMPS, start=1):
        tk.Label(gauche, text=nom, font=("Arial", 10), bg=BLANC, anchor="w", width=22
                 ).grid(row=i, column=0, padx=(15, 5), pady=5, sticky="w")
        entree = tk.Entry(gauche, width=9, font=("Arial", 11), justify="center",
                          relief="flat", highlightthickness=2,
                          highlightbackground=BORDURE, highlightcolor=BLEU)
        entree.insert(0, defaut)
        entree.grid(row=i, column=1, pady=5)
        entree.bind("<Return>", calculer_gravite)
        champs[cle] = entree
        tk.Label(gauche, text=f"{unite}\n[{mini} – {maxi}]", font=("Arial", 8),
                 bg=BLANC, fg="#6B7A90", justify="left"
                 ).grid(row=i, column=2, padx=(8, 15), sticky="w")

    tk.Button(gauche, text="Calculer la gravité", command=calculer_gravite,
              font=("Arial", 12, "bold"), bg=BLEU, fg="white",
              activebackground="#24508C", activeforeground="white",
              relief="flat", cursor="hand2", pady=8
              ).grid(row=9, column=0, columnspan=3, padx=15, pady=(14, 6), sticky="ew")

    tk.Button(gauche, text="Réinitialiser", command=reinitialiser,
              font=("Arial", 10), bg="#E4E9F0", relief="flat", cursor="hand2", pady=4
              ).grid(row=10, column=0, columnspan=3, padx=15, pady=(0, 10), sticky="ew")

   
    tk.Label(gauche, text="", bg=BLANC).grid(row=20, column=0, pady=6)

    # --- Colonne droite : résultat + graphiques ---
    droite = tk.Frame(corps, bg=FOND)
    droite.pack(side="left", fill="both", expand=True)

    carte = tk.Frame(droite, bg=BLANC, highlightbackground=BORDURE, highlightthickness=1)
    carte.pack(fill="x")

    tk.Label(carte, text="Score de gravité", font=("Arial", 10), bg=BLANC, fg="#6B7A90"
             ).pack(pady=(10, 0))
    etiquette_score = tk.Label(carte, text="—", font=("Arial", 30, "bold"),
                               bg=BLANC, fg=BLEU)
    etiquette_score.pack()
    etiquette_niveau = tk.Label(carte, text="Niveau : —", font=("Arial", 13, "bold"),
                                bg="#8A94A6", fg="white", padx=20, pady=4)
    etiquette_niveau.pack(pady=4)
    jauge = tk.Canvas(carte, width=460, height=44, bg=BLANC, highlightthickness=0)
    jauge.pack(pady=(4, 10))

    onglets = ttk.Notebook(droite)
    onglets.pack(fill="both", expand=True, pady=(10, 0))

    onglet_sortie = tk.Frame(onglets, bg=BLANC)
    onglet_entrees = tk.Frame(onglets, bg=BLANC)
    onglets.add(onglet_sortie, text="  Gravité  ")
    onglets.add(onglet_entrees, text="  Ensembles d'entrée  ")

    fig_sortie = Figure(figsize=(6, 3.2), dpi=100)
    canvas_sortie = FigureCanvasTkAgg(fig_sortie, master=onglet_sortie)
    canvas_sortie.get_tk_widget().pack(fill="both", expand=True)

    fig_entrees = Figure(figsize=(8, 4), dpi=100)
    canvas_entrees = FigureCanvasTkAgg(fig_entrees, master=onglet_entrees)
    canvas_entrees.get_tk_widget().pack(fill="both", expand=True)

    # Premier calcul au démarrage
    fenetre.after(200, calculer_gravite)
    fenetre.mainloop()


if __name__ == "__main__":
    lancer_interface()
