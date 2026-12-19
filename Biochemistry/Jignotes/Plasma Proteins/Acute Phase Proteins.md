---
status: pending
tags: []
subject: Biochemistry
topic: Plasma Proteins
up: 611
---
### ACUTE PHASE PROTEINS

Acute Phase Proteins (APPs) or Acute Phase Reactants are a specialized group of plasma proteins whose concentrations in the blood change significantly (by 50% to as much as 1000-fold) in response to acute [[inflammation]], infection, tissue injury, surgical trauma, or neoplastic conditions. 

#### Mechanism of Induction
1. **Trigger:** A stressful stimulus such as an [[Hospital Infection Control|infection]] or tissue injury triggers the body's innate immune system.
2. **Cytokine Release:** Mononuclear phagocytic cells, primarily [[macrophages]] and [[monocytes]], release inflammatory [[Cytokines|cytokines]] at the site of injury. The principal stimulators are Interleukin-1 (IL-1) and Interleukin-6 (IL-6), often acting alongside Tumor Necrosis Factor-alpha (TNF-$\alpha$).
3. **Hepatic Synthesis:** These cytokines travel through the bloodstream to the liver, where they act at the level of gene transcription in [[Bilirubin Metabolism|hepatocytes]] to drastically alter the synthesis of specific plasma proteins.

> [!warning] Diagram Alert
> Flowchart illustrating the mechanism of acute phase protein induction: Infection/Tissue Injury -> Macrophage activation -> Release of IL-1 and IL-6 -> Liver Hepatocytes -> Altered synthesis of Acute Phase Proteins

#### Classification of Acute Phase Proteins
Based on their response to inflammation, they are broadly classified into two categories:

**1. Positive Acute Phase Proteins** 
These are proteins whose plasma concentrations **increase** during an inflammatory response. Their primary physiological roles are to contain tissue damage, destroy invading microbes, clear cellular debris, and promote tissue repair.

| Positive Acute Phase Protein | Primary Function & Characteristics                                                                                                                                                                                   |
| :--------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **[[C-Reactive Protein]] (CRP)** | Increases up to 1000-fold. Named because it reacts with the C-polysaccharide of pneumococci. Stimulates the complement pathway and enhances macrophage phagocytosis (acts as an opsonin).                            |
| **Haptoglobin** | Binds free [[hemoglobin]] released from lysed erythrocytes, preventing oxidative tissue damage and the loss of iron through the kidneys.                                                                             |
| **$\alpha_1$-Antitrypsin** | A major serine protease inhibitor ([[serpin]]). Neutralizes tissue-destroying proteases (like neutrophil elastase) released during acute inflammation, shielding healthy tissues (especially the lungs) from damage. |
| **$\alpha_1$-Acid Glycoprotein (Orosomucoid)** | Exact inflammatory role is debated, but it promotes fibroblast growth for tissue repair and binds/transports [[progesterone]] and various drugs.                                                                     |
| **[[Fibrinogen]]** | A critical blood coagulation factor. Converted to [[Coagulation Cascade)\|fibrin]] to wall off the injured area, provide a foundation for clot formation, and prevent the spread of microbes.                        |
| **[[Ceruloplasmin]]** | A copper-transporting protein with ferroxidase activity. Acts as a plasma antioxidant by scavenging tissue-damaging free radicals produced during the inflammatory respiratory burst.                                |
| **$\alpha_2$-Macroglobulin** | A pan-proteinase inhibitor that traps and neutralizes a broad spectrum of attacking proteases via a "Venus flytrap" mechanism.                                                                                       |

*Mnemonic for Positive Acute Phase Proteins:* **"C HAFF C"**
* **C** - C-Reactive Protein
* **H** - Haptoglobin
* **A** - $\alpha_1$-Antitrypsin / $\alpha_1$-Acid Glycoprotein
* **F** - Fibrinogen
* **F** - Ferritin (intracellular iron storage, restricting free iron from bacteria)
* **C** - Ceruloplasmin

**2. Negative Acute Phase Proteins**
These are proteins whose plasma concentrations **decrease** during an inflammatory response. The body strategically downregulates their synthesis to save [[amino acids]] for the mass production of positive acute phase proteins.

*   **[[Albumin]]**: Decreased synthesis helps conserve amino acids and redistribute fluid out of the intravascular space (mild edema) to deliver antibodies to tissues.
*   **[[Iron|Transferrin]]**: Downregulation sequesters iron in the liver (bound to ferritin), creating an iron-poor environment in the blood that starves iron-dependent bacteria.
*   **Transthyretin** (Prealbumin): Used clinically to assess acute changes in nutritional status, but falls sharply in inflammation.
*   **Retinol Binding Protein (RBP)**: Levels drop concurrently with transthyretin.

*Mnemonic for Negative Acute Phase Proteins:* **"TART"**
* **T** - Transferrin
* **A** - Albumin
* **R** - Retinol Binding Protein
* **T** - Transthyretin

#### Clinical & Diagnostic Significance
*   **Marker of Inflammation:** The measurement of C-Reactive Protein (CRP) is widely used as a highly sensitive, though non-specific, biomarker to detect early phases of acute infection, tissue injury, or surgical trauma. 
*   **Cardiovascular Risk Assessment:** Levels of high-sensitivity C-reactive protein (hs-CRP) are utilized to predict the risk of coronary artery disease and [[atherosclerosis]]. Mild, chronic elevations of CRP indicate low-grade vascular inflammation.
*   **Monitoring Disease Progression:** Serial measurements of acute-phase proteins (like CRP and Haptoglobin) are used to monitor the progression of chronic inflammatory diseases (e.g.,[[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]]]) and the patient's response to therapy. When inflammation subsides, CRP levels fall rapidly, usually followed by a decrease in the ESR (ESR).
*   **Serum Protein Electrophoresis (SPEP):** In acute inflammation, the typical electrophoretic pattern shows a slight decrease in the Albumin band and prominent increases in the $\alpha_1$ and $\alpha_2$ globulin bands (due to spikes in $\alpha_1$-antitrypsin, haptoglobin, and $\alpha_2$-macroglobulin).


---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
