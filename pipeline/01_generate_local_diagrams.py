import os
import re
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
import matplotlib.pyplot as plt
import seaborn as sns
import warnings

# Unterdrückt irrelevante Warnungen im Output
warnings.filterwarnings("ignore")

print("--- Starte hochprofessionelle NLP Extraction & Bild-Generierung ---")

# 1. Dynamische Pfade (Damit der "Play"-Button immer funktioniert, egal wo du bist)
script_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.abspath(os.path.join(script_dir, ".."))

data_path = os.path.join(project_root, "data", "raw", "Womens Clothing E-Commerce Reviews.csv")
figures_dir = os.path.join(project_root, "reports", "figures")
reports_dir = os.path.join(project_root, "reports")

# Ordner automatisch erstellen, falls sie fehlen
os.makedirs(figures_dir, exist_ok=True)

# 2. Daten laden
try:
    print(f"Lade Daten aus: {data_path} ...")
    df = pd.read_csv(data_path)
    print(f"✅ Erfolg! {len(df)} Reviews geladen.")
except FileNotFoundError:
    print(f"❌ FEHLER: Datei nicht gefunden. Bitte stelle sicher, dass die CSV hier liegt: {data_path}")
    exit()

# Leere Texte entfernen
df = df.dropna(subset=['Review Text'])

# --- LOGIK 1: Was finden Kunden VOLLSTÄNDIG gut / schlecht? ---
def get_top_phrases(text_series, n=15):
    # Holt sich Wortkombinationen (Bigramme/Trigramme), da einzelne Wörter oft nutzlos sind
    vec = CountVectorizer(ngram_range=(2, 3), stop_words='english', max_features=n)
    matrix = vec.fit_transform(text_series)
    sum_words = matrix.sum(axis=0)
    words_freq = [(word, sum_words[0, idx]) for word, idx in vec.vocabulary_.items()]
    return pd.DataFrame(sorted(words_freq, key=lambda x: x[1], reverse=True), columns=['Phrase', 'Frequency'])

print("\nAnalysiere 23.000 Texte auf Pros und Cons...")
df_good = df[df['Rating'] >= 4]
df_bad = df[df['Rating'] <= 2]

pros_df = get_top_phrases(df_good['Review Text'], 15)
cons_df = get_top_phrases(df_bad['Review Text'], 15)

# BILD 1 GENERIEREN: Duales Bar-Chart für das Dashboard/Präsentation
print("Male Bild 1: The Good & The Bad...")
fig, axes = plt.subplots(1, 2, figsize=(16, 8))

sns.barplot(data=pros_df, x='Frequency', y='Phrase', ax=axes[0], palette='Greens_r')
axes[0].set_title("✅ Was Kunden LIEBEN (Top 15 Kaufargumente)", fontsize=16, fontweight='bold')
axes[0].set_xlabel("Häufigkeit in 4- & 5-Sterne Reviews")
axes[0].set_ylabel("")

sns.barplot(data=cons_df, x='Frequency', y='Phrase', ax=axes[1], palette='Reds_r')
axes[1].set_title("❌ Was Kunden HASSEN (Top 15 Retourengründe)", fontsize=16, fontweight='bold')
axes[1].set_xlabel("Häufigkeit in 1- & 2-Sterne Reviews")
axes[1].set_ylabel("")

plt.tight_layout()
bild1_pfad = os.path.join(figures_dir, "01_pros_vs_cons.png")
plt.savefig(bild1_pfad, dpi=300) # 300 DPI für gestochen scharfe Präsentationen
plt.close()


# --- LOGIK 2: Trend-Prognose & White Space (Was wünschen sich die Kunden?) ---
print("\nScanne Texte nach versteckten Kundenwünschen (Unmet Needs)...")
# Regex sucht nach Konditionalsätzen und Wünschen
wish_pattern = re.compile(r"([^.]*?(?:I wish|if only|would be nice|needs?|missing|too bad)[^.]*\.)", re.IGNORECASE)

wishes_list = []
for text in df['Review Text']:
    matches = wish_pattern.findall(text)
    for match in matches:
        wishes_list.append(match.strip())

wishes_raw_df = pd.DataFrame(wishes_list, columns=['Wished_Sentence'])
wishes_topics_df = get_top_phrases(wishes_raw_df['Wished_Sentence'], 20)

# BILD 2 GENERIEREN: Wünsche-Chart
print("Male Bild 2: Kundenwünsche...")
plt.figure(figsize=(12, 8))
sns.barplot(data=wishes_topics_df, x='Frequency', y='Phrase', palette='Blues_r')
plt.title("💡 Unmet Needs: Was Kunden sich zusätzlich wünschen", fontsize=18, fontweight='bold')
plt.xlabel("Häufigkeit der Nennung (Extrahiert aus unstrukturiertem Text)", fontsize=12)
plt.ylabel("Thema / Phrase", fontsize=12)
plt.tight_layout()
bild2_pfad = os.path.join(figures_dir, "02_customer_wishes.png")
plt.savefig(bild2_pfad, dpi=300)
plt.close()

# Speichere die rohen Beweise als CSV (Beweise für das Management)
csv_pfad = os.path.join(reports_dir, "200_Original_Customer_Wishes_Evidence.csv")
wishes_raw_df.head(200).to_csv(csv_pfad, index=False)

print("\n🎉 BÄM! Komplettes Text-Mining erfolgreich beendet.")
print(f"Schau in deinen Ordner: {reports_dir}")
print("1. 📊 figures/01_pros_vs_cons.png")
print("2. 📊 figures/02_customer_wishes.png")
print("3. 📝 200_Original_Customer_Wishes_Evidence.csv")