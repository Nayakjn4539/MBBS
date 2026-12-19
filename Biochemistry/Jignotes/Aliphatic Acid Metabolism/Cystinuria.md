---
status: pending
tags: []
subject: Biochemistry
topic: Aliphatic Acid Metabolism
up: 492
---

# Cystinuria

### Definition and Overview
Cystinuria (also known as Cystine-lysinuria) is one of the most common inherited [[inborn errors of metabolism]] affecting amino acid transport. It is inherited as an autosomal recessive condition and belongs to the classic Garrod's tetrad (which includes [[alkaptonuria]], [[albinism]], pentosuria, and cystinuria). 

### Etiology and Pathogenesis
The core pathophysiological mechanism behind cystinuria is a genetic defect affecting the specific carrier proteins located in the apical membrane of the proximal renal tubule and the intestinal epithelial cells.

*   **Gene Mutations**: The defect commonly involves mutations in the SLC3A1 gene or SLC7A9 gene, which encode for the Na-independent transporters of dibasic amino acids.
*   **Transport Failure**: Because of this defective carrier system, the kidneys fail to reabsorb certain amino acids from the glomerular filtrate back into the bloodstream. This leads to massive urinary excretion (25-40 times the normal amount) of four specific dibasic amino acids.

> **Mnemonic Alert!**
> Remember the amino acids lost in the urine using the mnemonic **COAL**:
> *   **C** = Cystine
> *   **O** = Ornithine
> *   **A** = [[Arginine]]
> *   **L** = [[Lysine]]

*   **Precipitation**: While ornithine, arginine, and lysine are relatively highly soluble, cystine is the least soluble among them, especially in the acidic pH of normal urine. As urine becomes concentrated, the excess cystine readily precipitates and forms cystine crystals and renal calculi (stones). 

> [!warning] Diagram Alert
> Flowchart showing the defective renal reabsorption of COAL amino acids leading to increased urinary concentration, precipitation in acidic pH, and subsequent formation of cystine stones in the urinary tract

### Clinical Manifestations
Patients with cystinuria typically present with symptoms related to recurrent nephrolithiasis (kidney stones) and secondary complications:
*   **Renal Colic**: Severe, sudden onset of flank pain radiating to the groin.
*   **Urinary Symptoms**: [[Hematuria]] (blood in the urine), crystalluria, and inability to pass urine properly.
*   **Complications**: The blockage of urine flow can lead to recurrent [[Treatment of Urinary Tract Infections|urinary tract infections]], [[obstructive uropathy]], and if left untreated in advanced cases, severe renal insufficiency or [[Acute renal failure|renal failure]].

### Diagnostic Evaluation

| Diagnostic Modality | Findings / Principle |
| :--- | :--- |
| **Urine Microscopy** | Reveals characteristic flat, **hexagonal crystals** of cystine in the urinary sediment. |
| **[[Cyanide-nitroprusside test]] (Lewis Test)** | A highly specific chemical screening test. Urine is made alkaline with ammonium hydroxide, and sodium cyanide is added to reduce cystine into cysteine. The addition of sodium nitroprusside yields a characteristic **magenta-red colored complex**. |
| **Radiological Imaging** | Cystine stones are mildly radiopaque and can often be detected on standard X-rays, although CT scan of the kidneys is definitive. Sometimes cystine combines with calcium to form larger stones. |
| **Chromatography** | High-performance liquid chromatography (HPLC) confirms specific aminoaciduria by detecting elevated levels of the COAL amino acids. |

*Note: The presence of hexagonal crystals in a patient who is not taking sulfa drugs is strongly pathognomonic for cystinuria.*

### Management and Treatment
The primary goal in managing cystinuria is to eliminate existing stones and prevent the formation of new cystine crystals by reducing urinary concentration and increasing solubility.

*   **Aggressive Hydration**: Ingestion of large amounts of fluids (water) day and night to maintain a high urinary volume and dilute the cystine concentration.
*   **Alkalinization of urine**: Administering oral [[sodium bicarbonate]] or potassium citrate to maintain an alkaline urinary pH, significantly improving the solubility of cystine.
*   **Dietary Modifications**: Implementing dietary sodium restriction and protein restriction, which helps to decrease the overall excretion rate of cystine. 
*   **Pharmacotherapy**: In refractory cases, administration of specific medications like [[D-penicillamine]] or tiopronin (cysteamine) may be used. These agents bind with cystine to form a mixed disulfide compound that is much more water-soluble than cystine alone.
*   **Surgical Intervention**: Advanced or obstructing renal calculi may necessitate surgical removal or lithotripsy.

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
