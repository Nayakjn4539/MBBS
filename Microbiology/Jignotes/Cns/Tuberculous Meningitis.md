---
status: pending
tags: []
subject: Microbiology
topic: Cns
up: 467
---

# Tuberculous Meningitis

Tuberculous meningitis (TBM) is the most common form of chronic bacterial meningitis, caused primarily by [[Mycobacterium tuberculosis]]. It occurs commonly in children, though it can affect any age group. The condition arises from the hematogenous dissemination of the tubercle bacilli to the [[central nervous system]] (CNS).

#### Cerebrospinal Fluid (CSF) Analysis
The examination of [[cerebrospinal fluid]] is the cornerstone for diagnosing tuberculous meningitis. 

| Parameter | Characteristic Finding in TBM |
| :--- | :--- |
| **CSF Pressure** | Moderately elevated (>180 mm of water). |
| **Appearance** | Forms a characteristic cobweb coagulum (or spider web clot) upon standing due to high fibrin content. |
| **Total Leukocyte Count** | Mild to moderate pleocytosis (10–500 cells/mm³). |
| **Predominant Cell Type** | [[Lymphocytes]]. |
| **Glucose** | Decreased (20–40 mg/dL). |
| **Total Proteins** | Markedly increased (100–500 mg/dL). |
| **Chloride** | Raised levels. |

*Mnemonic to remember CSF findings in TB Meningitis:* **C-L-I-P-S**
*   **C**obweb coagulum
*   **L**ymphocytes predominate
*   **I**ncreased pressure
*   **P**rotein is markedly elevated
*   **S**ugar (glucose) is decreased

#### Laboratory Diagnosis
Because the bacillary load in the cerebrospinal fluid is characteristically low, a multi-modal approach is required for confirmation. 

> [!warning] Diagram Alert
> flowchart showing the sequence of diagnostic tests for tuberculous meningitis starting from CSF collection, showing parallel pathways for microscopy, molecular detection via PCR, and prolonged culture on LJ medium

*   **Direct Microscopy:**
    *   Smears are stained using the Acid-Fast Staining technique (e.g., Ziehl-Neelsen stain) to reveal acid-fast, non-filamentous bacilli that are weakly gram-positive.
    *   Microscopic examination of the cobweb coagulum itself yields better detection rates than examining the fluid alone. 
*   **Molecular Diagnostics:**
    *   **[[Molecular Diagnostics|Polymerase chain reaction]] (PCR):** Highly recommended due to the paucibacillary nature of the disease. It detects specific mycobacterial genes, such as the IS6110 gene.
    *   **[[National Tuberculosis Elimination Program|CBNAAT]] (Cartridge Based Nucleic Acid Amplification Test):** Also known as GeneXpert, it detects the presence of the organism alongside the *rpoB* gene, which indicates rifampicin resistance.
*   **Culture Methods:**
    *   Culture remains the gold standard but is time-consuming (takes up to 2 months). 
    *   Specimens are cultivated on specialized media such as the Lowenstein-Jensen medium.
*   **Supportive Tests:**
    *   **Interferon gamma release assay (IGRA):** Blood test measuring the cell-mediated immune response to specific TB antigens.
    *   **[[Tuberculosis\|Mantoux test]]:** Demonstrates a Type 4 hypersensitivity reaction to mycobacterial antigens.

#### Treatment Protocol
The treatment for tuberculous meningitis requires a prolonged regimen of antitubercular drugs due to the necessity of penetrating the blood-brain barrier and eradicating slow-growing organisms. 

*   **Intensive Phase:** 2 months of **HRZE** (Isoniazid, Rifampicin, Pyrazinamide, Ethambutol).
*   **Continuation Phase:** 10 months of **HRE** (Isoniazid, Rifampicin, Ethambutol).

*Mnemonic for TBM Treatment Duration:* **"2 HRZE, 10 HRE"** 
**2** **H**eroes **R**un **Z**ealously **E**verywhere, then **10** **H**eroes **R**un **E**lsewhere.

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
