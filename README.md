# E-Commerce Text Mining: From Unstructured Reviews to Business ROI

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![NLP](https://img.shields.io/badge/NLP-N--Grams%20%7C%20Regex-green.svg)
![Focus](https://img.shields.io/badge/Focus-Business%20Analytics-orange.svg)

## 🎯 Executive Summary
Dieses Projekt demonstriert die Transformation von über 23.000 unstrukturierten Kundenbewertungen in datengetriebene Handlungsempfehlungen für das Management. Anstatt reiner Sentiment-Werte ("Gut vs. Schlecht") extrahiert die NLP-Pipeline spezifische **Kaufargumente, Retourengründe und unbefriedigte Kundenbedürfnisse (Unmet Needs)**.

Den finalen Management One-Pager mit konkreten Handlungsempfehlungen finden Sie hier: 
📄 **[3 Business Recommendations One-Pager](reports/10_Business_Recommendations_OnePager.md)**

---

## 📊 Visualisierung der Ergebnisse

### 1. Was Kunden lieben vs. was Retouren auslöst
![Pros vs Cons](reports/figures/01_pros_vs_cons.png)

### 2. White Space Analysis: Unmet Needs
![Customer Wishes](reports/figures/02_customer_wishes.png)

*Die rohen, extrahierten Kunden-Zitate liegen als CSV unter `reports/200_Original_Customer_Wishes_Evidence.csv`*

---

## 🛠️ Technische Umsetzung (Methodik)
* **Data Processing:** Bereinigung und Strukturierung von Kaggle E-Commerce Daten via `pandas`.
* **Feature Extraction (NLP):** Einsatz von `CountVectorizer` für N-Gram-Extraktion (Bigramme/Trigramme).
* **Reguläre Ausdrücke (Regex):** Gezieltes Scannen nach Konditionalsätzen und Frustrationen.
* **Visualisierung:** Hochauflösende, C-Level-taugliche Diagramme via `seaborn` und `matplotlib`.
