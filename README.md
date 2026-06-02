<div align="center">

# 🗣️ E-Commerce Text Mining: Reviews to Business ROI

[![Python](https://img.shields.io/badge/Language-Python_3.10%2B-blue?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Scikit-Learn](https://img.shields.io/badge/NLP-Scikit--Learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)](https://scikit-learn.org/)
[![Pandas](https://img.shields.io/badge/Data-Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![Visualization](https://img.shields.io/badge/Viz-Seaborn_%7C_Matplotlib-8E44AD?style=for-the-badge)](#)
[![Focus](https://img.shields.io/badge/Focus-Business_Analytics-emerald?style=for-the-badge)](#)

**Transformation von >23.000 unstrukturierten Kundenbewertungen in datengetriebene Handlungsempfehlungen.**

*Geht über simple "Good vs. Bad"-Sentiment-Analysen hinaus und extrahiert spezifische Kaufargumente, Retourengründe und unbefriedigte Kundenbedürfnisse (White Space Analysis).*

---
</div>

## 🎯 Executive Summary & Management Report

Das ultimative Ziel dieser NLP-Pipeline ist nicht das Modell selbst, sondern der Business-Impact. Das System analysiert Rohdaten und übersetzt sie in strategische Empfehlungen für das Produkt- und Marketing-Team.

> **📄 Haupt-Artefakt:** [Hier klicken für den 3 Business Recommendations One-Pager](reports/10_Business_Recommendations_OnePager.md)

---

## 📊 Visualisierungen & Insights

Die Ergebnisse der Textanalyse sind für das C-Level grafisch aufbereitet. *(Klicke auf die Links, um die generierten Grafiken zu sehen)*:

* 🟢 **[Was Kunden lieben vs. was Retouren auslöst](reports/figures/01_pros_vs_cons.png)**: Kontrastierung der stärksten Bigramme/Trigramme aus 5-Sterne- vs. 1-Stern-Bewertungen.
* 💡 **[White Space Analysis: Unmet Needs](reports/figures/02_customer_wishes.png)**: Visualisierung der am häufigsten geforderten, aber fehlenden Features.
* 🗂️ **[Rohdaten-Beweise (Evidence)](reports/200_Original_Customer_Wishes_Evidence.csv)**: Eine exportierte `.csv`-Datei mit den ungefilterten Original-Zitaten der Kunden als Backup für die Geschäftsführung.

---

## 🛠️ Technische Methodik & NLP-Pipeline

Die Architektur folgt Best Practices für performantes Data Processing und Feature Extraction:

| Pipeline-Schritt | Eingesetzte Technologie & Logik |
| :--- | :--- |
| **🧹 Data Processing** | Bereinigung und Strukturierung der Kaggle E-Commerce Rohdaten via `pandas`. Entfernung von Stopwords, HTML-Tags und Duplikaten. |
| **🧠 Feature Extraction** | Einsatz des `CountVectorizer` zur Generierung von N-Grams. Identifikation signifikanter Bigramme (2-Wort-Phrasen) und Trigramme. |
| **🔍 Pattern Matching** | Gezieltes Scannen via **Regular Expressions (Regex)** zur Identifikation von Frustrationen, Konditionalsätzen und "Wunsch"-Formulierungen (*"I wish it had..."*). |
| **📈 C-Level Reporting** | Programmierung hochauflösender, farblich codierter und entscheidungsorientierter Diagramme via `seaborn` und `matplotlib`. |

---

## 🚀 Quick Start (Lokales Setup)

<details>
<summary><b>🛠️ Installation & Ausführung (Hier klicken zum Aufklappen)</b></summary>

### 1. Umgebung aufsetzen
```bash
pip install -r requirements.txt
