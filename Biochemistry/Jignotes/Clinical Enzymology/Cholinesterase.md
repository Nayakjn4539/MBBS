---
status: pending
tags: []
subject: Biochemistry
topic: Clinical Enzymology
up: 143
---

# Cholinesterase

### Cholinesterases in Clinical Enzymology

Cholinesterases (ChE) are a group of specialized [[Enzyme|enzymes]] that catalyze the hydrolysis of choline esters into free choline and carboxylic acid. In clinical enzymology, the measurement of these enzymes is a crucial diagnostic and prognostic tool, particularly for pesticide poisoning, genetic testing prior to anesthesia, and evaluating hepatic synthetic function.

> [!warning] Diagram Alert
> Classification, tissue distribution, and target substrates of Type 1 and Type 2 Cholinesterases

#### Types of Cholinesterases
There are two distinct types of cholinesterase enzymes in the human body, differentiated by their tissue distribution, substrate specificity, and clinical utility:

| Feature | True Cholinesterase (Type I) | Pseudocholinesterase (Type II) |
| :--- | :--- | :--- |
| **Alternative Names** | Acetylcholinesterase (AChE) | Butyrylcholinesterase, Serum cholinesterase |
| **Primary Location** | Nerve endings, synapses, and red blood cells (RBCs) | Synthesized in liver cells, secreted into [[Blood\|blood plasma]]; also in heart muscle and intestine |
| **Substrate Specificity** | Highly specific for [[acetylcholine]] | Nonspecific; hydrolyzes various acyl esters and succinylcholine |
| **Physiological Role** | Rapid destruction of acetylcholine at the neuromuscular junction | Hydrolysis of circulating esters and drug metabolism |

*Note: The level of true cholinesterase inside red blood cells is directly proportional to the [[Red Cells|reticulocyte count]], as newly formed RBCs contain high levels of the enzyme which slowly decline as the cell ages*.

#### Normal Reference Values
The normal values for serum pseudocholinesterase vary slightly depending on the specific assay methodology utilized:
*   **De la Huerga method:** 2.17 to 5.17 IU/mL
*   **Michaelis method:** 1.05 to 2.45 units/mL

#### Clinical Significance & Diagnostic Applications

**1. Organophosphorus Insecticide Poisoning**
*   Compounds like parathione (an organophosphorus insecticide) bind to and **irreversibly inhibit** cholinesterase in both red blood cells and plasma.
*   Measurement of RBC cholinesterase or serum pseudocholinesterase levels is the primary diagnostic marker to determine the amount of exposure and severity of toxicity in agricultural or industrial workers.

**2. Scoline Apnea (Succinylcholine Apnea)**
*   Succinylcholine is a widely utilized depolarizing muscle relaxant administered during general anesthesia. As a structural analog of acetylcholine, it competitively fixes onto post-synaptic receptors.
*   Normally, succinylcholine is rapidly hydrolyzed and deactivated by liver-derived pseudocholinesterase within 2–4 minutes.
*   In individuals with a genetically transmitted absence or mutation of pseudocholinesterase, the drug cannot be effectively metabolized.
*   This results in severely prolonged drug action, leading to extended respiratory paralysis known as scoline apnea (often termed the "nightmare of the anesthetist"). 

**3. Marker of Hepatic Protein Synthesis**
*   Because pseudocholinesterase is synthesized by [[Bilirubin Metabolism|hepatocytes]], its serum concentration serves as a reliable marker of the liver's protein-synthesizing capacity.
*   Unlike transaminases (which spike during acute injury), serum cholinesterase levels **decrease** during acute liver diseases, cirrhosis, and states of hepatic parenchymal destruction.

**4. Other Pathological Alterations in Plasma Levels**
Changes in the plasma concentration of pseudocholinesterase are associated with specific disease states:

| Decreased Levels (Hypocholinesterasemia) | Increased Levels (Hypercholinesterasemia) |
| :--- | :--- |
| Acute liver diseases |[[General Medicine/Jignotes/Renal/Nephrotic Syndrome]]] |
| Organophosphorus poisoning | |
| Severe [[Immunization during illness#Malnutrition\|malnutrition]] | |
| Acute infectious diseases | |

> **Mnemonic for Decreased Cholinesterase**:
> **M**y **L**iver **P**oisoned **I**n **S**urgery
> **M**alnutrition
> **L**iver disease (acute/cirrhosis)
> **P**oisoning (Organophosphates)
> **I**nfections (acute)
> **S**coline apnea (genetic deficiency)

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
