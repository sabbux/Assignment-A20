# Protocollo Sperimentale – Assignment A20

Documento definito **a priori** (prima dell'esecuzione dei test statistici) per garantire rigore metodologico, trasparenza e riproducibilità dell'analisi.

---

## 1. Domanda di ricerca e unità di analisi
- **Traccia:** `A20` – Associazioni tra biomarcatori epatici
- **Domanda di ricerca:** *Le distribuzioni dei biomarcatori epatici (ALT, AST, GGT) differiscono tra le categorie diagnostiche del dataset HCV Data?*
- **Unità di analisi:** Singolo soggetto ($N = 615$ soggetti iniziali nel dataset *HCV Data*, UCI ID `571`).
- **Biomarcatori target:** Alanina aminotransferasi (**ALT**), aspartato aminotransferasi (**AST**) e gamma-glutamil transferasi (**GGT**), misurati su analizzatore Roche Modular P800 nella coorte di origine.
- **Unità di misura (`U/L`):** Tutti e tre i biomarcatori sono espressi in **U/L** (*Unità per Litro*, equivalente a IU/L). In biochimica clinica questa unità non misura la massa dell'enzima, ma la sua **attività catalitica** in un litro di siero: 1 U corrisponde alla quantità di enzima capace di catalizzare la trasformazione di $1\,\mu\text{mol}$ di substrato al minuto in condizioni standard.
- **Natura dell'analisi:** Descrittiva e inferenziale su associazioni osservative. I risultati **non** implicano causalità né definiscono criteri clinici o diagnostici.

---

## 2. Ipotesi formulate a priori
Sulla base della letteratura consultata (Kwo et al., 2017; Lichtinghagen et al., 2013; Hoffmann et al., 2018):
- **Ipotesi nulla ($H_0$):** Le distribuzioni di ALT, AST e GGT non differiscono tra le categorie diagnostiche del dataset, né globalmente né all'interno delle fasce di età.
- **Ipotesi alternativa ($H_1$):** Almeno una categoria diagnostica presenta una distribuzione significativamente spostata per uno o più biomarcatori rispetto ai donatori di sangue, e tali differenze persistono (almeno in parte) dopo la stratificazione per età.
  - *Nota attesa dalla letteratura:* Non si ipotizza necessariamente un andamento monotono crescente con la gravità per tutti i marcatori; in particolare, nella cirrosi avanzata l'ALT può ridursi sensibilmente rispetto all'epatite/fibrosi, mentre AST e GGT tendono a restare elevati con forte variabilità e valori estremi.
- **Criteri decisionali:**
  - *Coerente con $H_1$:* Differenze distributive con dimensione dell'effetto non trascurabile ($|\delta|$ di Cliff moderato o grande), intervalli di confidenza al 95% che non includono lo zero, p-value corretti $< 0.05$ e conferma tramite test di permutazione.
  - *Indebolisce $H_1$:* Dimensioni dell'effetto trascurabili, intervalli di confidenza ampi/compatibili con lo zero, oppure scomparsa delle associazioni una volta stratificato per età.

---

## 3. Gestione dei dati e criteri di esclusione
- **Valori mancanti (`NaN`):** Documentati per ogni variabile e per ogni categoria. Per preservare la massima numerosità dei gruppi patologici (già piccoli), si adotta un'esclusione *pairwise* per singolo biomarcatore (riportando sempre $n$ effettivo per ogni test e tabella), verificando in parallelo l'eventuale impatto di un'analisi *complete-case*.
- **Duplicati:** Controllo esplicito di eventuali righe o ID duplicati prima dei test.
- **Valori estremi (outlier):** **Non** vengono rimossi arbitrariamente, in quanto valori molto elevati di ALT, AST e GGT sono biologicamente plausibili nelle patologie epatiche; vengono invece segnalati esplicitamente e gestiti tramite statistiche robuste (non parametriche) e scale logaritmiche nei grafici.

---

## 4. Piano sperimentale: passaggi obbligatori e facoltativi

### A. Passaggi obbligatori (core della traccia A20 e delle linee guida)
1. **Analisi esplorativa (EDA):**
   - Documentazione di valori mancanti, duplicati, unità di misura (`U/L`), numerosità ($n$) per categoria, distribuzione dell'età e segnalazione dei valori estremi per ALT, AST e GGT.
2. **Statistiche descrittive per categoria:**
   - Calcolo di numerosità effettiva ($n$), **mediana**, **intervallo interquartile (IQR)**, range (min–max) e percentili (5°–95°).
3. **Confronto principale (non parametrico):**
   - **Test globale:** Kruskal-Wallis per ciascun biomarcatore con dimensione dell'effetto **epsilon-quadro ($\epsilon^2$)**.
   - **Confronti a coppie principali:** Mann-Whitney U per ciascuna categoria patologica rispetto al gruppo di riferimento *Blood Donor*, accompagnato da **Cliff's delta ($\delta \in [-1, 1]$)** come dimensione dell'effetto robusta agli outlier, **IC al 95% via bootstrap** ($1.000$ repliche, `SEED = 42`) e correzione per confronti multipli **Benjamini-Hochberg (FDR, $\alpha = 0.05$)**.
4. **Controllo metodologico principale (test di permutazione):**
   - Permutazione casuale delle etichette di categoria ($2.000$ iterazioni, `SEED = 42`) per costruire la distribuzione nulla della statistica di Kruskal-Wallis e calcolare un p-value empirico, verificando che le differenze osservate non dipendano dal caso o dallo sbilanciamento dei gruppi.
5. **Stratificazione per fasce di età definite a priori:**
   - Suddivisione in tre fasce prima dei test: **`< 40 anni`**, **`40–55 anni`** e **`> 55 anni`**.
   - Esecuzione dei confronti solo per i sottogruppi con **$n \ge 5$** soggetti per categoria; i sottogruppi con $n < 5$ vengono comunque riportati nella tabella di contingenza e segnalati esplicitamente come non informativi per l'inferenza.
   - Confronto tra risultati stratificati e analisi complessiva per discutere il possibile ruolo confondente dell'età.
6. **Output finali minimi:**
   - Almeno una tabella quantitativa completa (numerosità, mediane, IQR, dimensioni dell'effetto, IC/p-value corretti) e almeno due grafici commentati (boxplot globale e confronto stratificato per fasce di età).

### B. Passaggi facoltativi (estensioni di robustezza)
1. **Analisi di sensibilità sulle categorie:**
   - Ripetizione del confronto principale escludendo la categoria *suspect Blood Donor* (numericamente ridotta e clinicamente ambigua) per valutare la stabilità delle stime.
2. **Confronti a coppie estesi:**
   - Estensione dei test Mann-Whitney U e del Cliff's delta (con IC bootstrap e correzione FDR) anche a tutte le coppie tra stadi patologici (*Hepatitis* vs *Fibrosis*, *Hepatitis* vs *Cirrhosis*, *Fibrosis* vs *Cirrhosis*), utile per verificare l'andamento non monotono dell'ALT segnalato in letteratura.
3. **Verifica *complete-case*:**
   - Ripetizione delle statistiche descrittive sul sottoinsieme privo di qualsiasi valore mancante per confermare che l'esclusione *pairwise* non introduca distorsioni.

---

## 5. Riproducibilità e riferimenti principali
- **Seed globale fisso:** `SEED = 42` per tutte le procedure stocastiche (bootstrap e permutazioni).
- **Riferimenti bibliografici:**
  1. Lichtinghagen, R., Klawonn, F., & Hoffmann, G. (2020). *HCV data* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5D612
  2. Hoffmann, G., Bietenbeck, A., Lichtinghagen, R., & Klawonn, F. (2018). Using machine learning techniques to generate laboratory diagnostic pathways—a case study. *Journal of Laboratory and Precision Medicine*, 3:58. https://doi.org/10.21037/jlpm.2018.06.01
  3. Lichtinghagen, R., Pietsch, D., Bantel, H., Manns, M. P., Brand, K., & Bahr, M. J. (2013). The Enhanced Liver Fibrosis (ELF) score: Normal values, influence factors and proposed cut-off values. *Journal of Hepatology*, 59(2), 236–242. https://doi.org/10.1016/j.jhep.2013.03.016
  4. Kwo, P. Y., Cohen, S. M., & Lim, J. K. (2017). ACG Clinical Guideline: Evaluation of Abnormal Liver Chemistries. *American Journal of Gastroenterology*, 112(1), 18–35. https://doi.org/10.1038/ajg.2016.517