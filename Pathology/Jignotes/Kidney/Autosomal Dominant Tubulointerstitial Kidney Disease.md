---
status: pending
tags: []
subject: Pathology
topic: Kidney
up: 708
---

# Autosomal Dominant Tubulointerstitial Kidney Disease

### Important Clinical Note
*Please be advised that the specific modern diagnostic classification, genetic details (e.g., UMOD, MUC1 mutations), and specific clinical presentations of Autosomal Dominant Tubulointerstitial Kidney Disease (ADTKD) are not explicitly detailed in the provided sources. The provided texts predominantly describe its historical counterpart under the umbrella term Nephronophthisis-medullary cystic disease complex and the general principles of tubulointerstitial diseases. The detailed genetic and clinical correlations below incorporate external medical knowledge to provide a comprehensive, exam-ready response; independent verification of this supplementary information is recommended.*

### Disease Overview & Nomenclature
Autosomal Dominant Tubulointerstitial Kidney Disease (ADTKD) represents a group of rare, inherited renal disorders characterized by progressive tubulointerstitial damage leading to [[chronic renal failure]]. 
*   Historically, this condition was grouped alongside pediatric diseases under the term Nephronophthisis-medullary cystic disease complex.
*   It was previously known by several names, including Medullary Cystic Kidney Disease (MCKD), Familial Juvenile Hyperuricemic Nephropathy (FJHN), and Uromodulin-associated kidney disease. 
*   Because medullary cysts are often a late finding or absent altogether, the disease is now formally classified based on the underlying genetic mutation and its tubulointerstitial pathology rather than the presence of cysts.

### Aetiology and Genetics
The pathogenesis of ADTKD involves mutations in genes responsible for normal tubular function and structural integrity. The inheritance pattern is strictly **autosomal dominant**. 

*Mnemonic to remember the major genetic subtypes:* **MURA-H**
*   **M** – MUC1 gene (Mucin-1): Encodes a glycoprotein; mutations cause intracellular accumulation of toxic proteins in the renal tubules.
*   **U** – UMOD gene (Uromodulin): Encodes the Tamm-Horsfall protein (normally secreted by the ascending loop of Henle). Mutations lead to defective secretion and toxic buildup of the protein within the tubular cells.
*   **R** – REN gene (Renin): Regulates blood pressure and fluid balance.
*   **A** – **Autosomal Dominant** (Inheritance pattern)
*   **H** – HNF1B gene (Hepatocyte Nuclear Factor 1-Beta): A transcription factor involved in organ development.

> [!warning] Diagram Alert
> flowchart showing genetic mutation leading to toxic intracellular protein accumulation, subsequent tubular cell death, secondary interstitial fibrosis, and ultimate progression to end-stage renal disease

### Pathophysiology
ADTKD is a primary tubulointerstitial disease. 
1.  **Protein Accumulation:** Genetic mutations lead to the production of misfolded proteins (e.g., mutant uromodulin or mucin-1).
2.  **Tubular Injury:** These abnormal proteins accumulate in the endoplasmic reticulum of tubular epithelial cells, causing chronic cellular stress, apoptosis, and subsequent tubular atrophy.
3.  **Fibrosis:** The chronic tubular injury triggers an inflammatory cascade, resulting in progressive interstitial fibrosis.
4.  **Glomerular Sparing (Initially):** Unlike primary glomerular diseases, the glomeruli are initially spared but undergo secondary [[glomerulosclerosis]] as nephrons are progressively destroyed.

### Morphologic Features
**Gross Pathology:**
*   Kidneys are typically normal in size early on but become small and contracted as chronic renal failure progresses.
*   Corticomedullary cysts or medullary cysts may be observed, but they are *not* a prerequisite for diagnosis and are frequently absent in early stages.

**Microscopic Pathology:**
*   **Tubules:** Marked tubular atrophy, irregular thickening and splitting of the tubular basement membrane, and tubular dilatation.
*   **Interstitium:** Extensive interstitial fibrosis with a sparse, non-specific mononuclear inflammatory infiltrate.
*   **Glomeruli:** Mostly normal in the early disease course; late stages demonstrate secondary global glomerulosclerosis. 
*   **Immunofluorescence:** Typically negative for immune complexes, distinguishing it from immune-mediated [[glomerulonephritis]].

### Clinical Features
Patients generally present with an insidious onset and lack the classic signs of glomerular disease (like massive edema or severe hypertension).
*   **Progressive Renal Decline:** Gradual onset of azotaemia and uraemia progressing to end-stage renal disease (ESRD) typically in adulthood (ages 30 to 60).
*   **Hyperuricaemia & Gout:** A hallmark finding, especially in UMOD and REN mutations. Patients frequently present with early-onset gout (often in their teenage years or twenties) due to reduced fractional excretion of uric acid.
*   **Urine Concentrating Defect:** Because the damage targets the tubules and the [[loop of Henle]] (where concentration occurs), patients may experience mild polyuria and polydipsia.
*   **Bland Urine Sediment:** Due to the tubulointerstitial nature of the disease, urine typically lacks red blood cell casts or significant amounts of protein. 

### Laboratory Investigations and Diagnosis
1.  **Urine Analysis:** Bland urine sediment; trace to absent [[proteinuria]]; no haematuria.
2.  **Blood Chemistry:** Elevated blood urea nitrogen (BUN) and serum creatinine indicating renal impairment. Disproportionately elevated serum [[Uric Acid Synthesis Inhibitors|uric acid]] levels.
3.  **Imaging (Ultrasound):** Normal to small-sized kidneys. Cysts may occasionally be visualized at the corticomedullary junction, but imaging is often unremarkable.
4.  **Renal Biopsy:** Reveals non-specific [[tubulointerstitial nephritis]] (fibrosis and tubular atrophy) without primary glomerular disease.
5.  **Genetic Testing:** The definitive diagnostic gold standard. Identifies specific mutations (UMOD, MUC1, REN, HNF1B).

### Differential Diagnosis: Medullary Cystic Diseases
Historically, ADTKD was confused with other diseases causing cysts in the renal medulla. It is critical to differentiate them based on genetics, age of onset, and clinical severity.

| Feature | ADTKD (Historically Medullary Cystic Disease) | [[Nephronophthisis]] | Medullary Sponge Kidney |
| :--- | :--- | :--- | :--- |
| **Inheritance** | Autosomal Dominant | Autosomal Recessive | Sporadic (mostly) / Innocuous |
| **Age of Onset of ESRD** | Adulthood (30s-60s) | Childhood / Juvenile | Normal renal function (Rarely causes ESRD) |
| **Pathology** | Tubulointerstitial fibrosis | Tubulointerstitial fibrosis | Cystic dilatation of papillary ducts in the medulla |
| **Key Associations** | Hyperuricaemia, early-onset Gout | Extra-renal manifestations (e.g., retinitis pigmentosa, liver fibrosis) | Renal calculi (stones), haematuria, recurrent UTI |
| **Prognosis** | Progressive chronic renal failure | Progressive chronic renal failure | Excellent (benign condition) |

---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
        nav += "** &emsp; | &emsp; **";
        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }
        nav += "**";
        dv.paragraph(nav);
    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
---
