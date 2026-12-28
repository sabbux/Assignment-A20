# Assignment-A20 – Associazioni tra biomarcatori epatici

Repository per l'analisi statistica riproducibile delle associazioni tra biomarcatori epatici (**ALT**, **AST**, **GGT**) nell'ambito dell'assignment del corso di *"Strumenti Formali per la Bioinformatica"* dell'Università degli Studi di Salerno (A.A. 2026/2027).

## Obiettivo
Rispondere alla domanda di ricerca della traccia **A20**: *le distribuzioni dei biomarcatori ALT, AST e GGT differiscono tra le categorie diagnostiche del dataset HCV Data?* L'analisi descrive le associazioni presenti nei dati, senza inferenza causale o clinica.

## Dataset
- **Nome:** HCV data (UCI Machine Learning Repository, ID `571`)
- **Autori:** Lichtinghagen, R., Klawonn, F., & Hoffmann, G. (2020)
- **DOI:** https://doi.org/10.24432/C5D612
- **URL:** https://archive.ics.uci.edu/dataset/571/hcv+data
- **Licenza:** Creative Commons Attribution 4.0 International (CC BY 4.0)

## Struttura del repository
```text
assignment-A20/
├── README.md               # Obiettivo, metadati del dataset e istruzioni di riproducibilità
├── PROTOCOL.md             # Protocollo sperimentale definito a priori (ipotesi, metriche e controlli)
├── requirements.txt        # Dipendenze Python e relative versioni
├── data/
│   ├── download_data.py    # Script per scaricare il dataset da UCI ML Repository
│   └── hcvdat0.csv         # Dataset grezzo (615 righe x 14 colonne)
├── src/                    # Script Python per EDA, analisi statistica, controlli e grafici
├── results/                # Tabelle quantitative e figure finali
└── report.pdf              # Relazione scientifica finale
```

## Istruzioni di esecuzione

### 1. Clona il repository
```bash
git clone https://github.com/sabbux/Assignment-A20.git
cd assignment-A20
```

### 2. Crea e attiva l'ambiente virtuale
```bash
python -m venv .venv
```
- **Windows (PowerShell):**
  ```powershell
  .venv\Scripts\Activate.ps1
  ```
- **Windows (CMD):**
  ```cmd
  .venv\Scripts\activate.bat
  ```
- **macOS / Linux:**
  ```bash
  source .venv/bin/activate
  ```

### 3. Installa le dipendenze
```bash
pip install -r requirements.txt
```

### 4. Scarica il dataset
```bash
python data/download_data.py
```

### 5. Esegui le analisi
Esegui gli script presenti in `src/` nell'ordine indicato dai prefissi numerici (seed fisso `SEED = 42` per garantire la piena riproducibilità).

## Gruppo A20
- Francesco Sabetta
- Camilla Piceda