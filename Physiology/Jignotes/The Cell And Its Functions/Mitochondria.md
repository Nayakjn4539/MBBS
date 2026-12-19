---
status: pending
tags: []
subject: Physiology
topic: The Cell And Its Functions
up: 19
---
# Mitochondria

Mitochondria are widely recognized as the "powerhouses" of the cell. They are essential [[Organization of the cell#Intracellular Organelles|intracellular organelles]] responsible for extracting energy from nutrients and converting it into [[adenosine triphosphate]] (ATP), which drives nearly all cellular functions.

#### Origin and General Characteristics
*   **Endosymbiotic Theory:** Mitochondria evolved over a billion years ago from aerobic bacteria engulfed by early eukaryotic cells.
*   **Quantity:** The number of mitochondria per cell varies drastically (from less than a hundred to several thousand) depending on the metabolic requirements of the tissue. They are highly abundant in cardiomyocytes (heart muscle cells), [[Bilirubin Metabolism|hepatocytes]] (liver cells), and skeletal muscle cells, but relatively sparse in adipocytes (fat cells).
*   **Morphology:** They range in shape from globular to cigar-shaped or filamentous. Their dimensions vary from a few hundred nanometers to 1 micrometer in diameter and up to 7 micrometers in length. 

> [!warning] Diagram Alert
> A detailed cross-sectional drawing of a mitochondrion showing the outer membrane, intermembrane space, highly folded inner membrane (cristae), and the central matrix containing mitochondrial DNA and ribosomes

#### Structural Organization 
The structure of the mitochondrion is highly specialized to facilitate its role in [[Blood Glucose Regulation|energy metabolism]]:

1.  **Outer Mitochondrial Membrane:** 
    *   Forms a continuous envelope around the organelle.
    *   Composed of [[phospholipids]], [[cholesterol]], and specialized membrane proteins called porins.
    *   Highly permeable to molecules weighing less than 5000 Daltons.
2.  **[[Mitochondria|Intermembrane Space]]:** The compartment situated between the outer and inner membranes, into which protons (H+) are pumped during ATP synthesis.
3.  **Inner Mitochondrial Membrane:** 
    *   Extensively folded into shelves or tubules called **cristae**, which drastically increase the surface area for chemical reactions.
    *   The number of cristae fluctuates based on cellular activity (more during the resting state, fewer in the actively respiring state).
    *   Houses the [[cytochromes]] of the [[electron transport chain]] and the enzymes responsible for [[Oxidative Phosphorylation|oxidative phosphorylation]].
4.  **Mitochondrial Matrix:** 
    *   The central cavity filled with an amorphous, gel-like substance.
    *   Contains the highly concentrated enzymes required for the [[citric acid cycle]] (Krebs cycle) and [[Hepatic Fatty Acid Oxidation|fatty acid oxidation]].
    *   Houses [[mitochondrial DNA]] (mtDNA), [[ribosomes]], and machinery for protein synthesis.

#### Major Mitochondrial Enzymes

| Membrane Location | Key Enzymes |
| :--- | :--- |
| **Outer Membrane** | Cytochrome b5, Fatty acid CoA synthase, Phospholipase A, Nucleoside diphosphokinase |
| **Inner Membrane** | Cytochrome b, C1, C, a, and a3, NADPH dehydrogenase, Succinate dehydrogenase, Electron transferring flavoproteins |

#### Mitochondrial DNA (mtDNA) & Replication
*   **Genome Structure:** Circular double-stranded DNA (dsDNA) consisting of roughly 16,500 base pairs.
*   **Inheritance:** Exclusively maternal (derived entirely from the ovum).
*   **Mutation Rate:** mtDNA is approximately 10 times more prone to mutations than nuclear DNA, largely due to ineffective DNA repair mechanisms and proximity to [[reactive oxygen species]].
*   **Replication:** Capable of self-replication independent of the cell cycle. However, 99% of the proteins functioning within mitochondria are coded by nuclear DNA and imported into the organelle.

#### Functions of Mitochondria
*   **Energy Production:** Extraction of energy from nutrients to form ATP.
*   **Calcium Storage:** The mitochondria act as intracellular sinks for calcium, heavily influencing [[calcium homeostasis]].
*   **Cell Death:** Regulation of [[apoptosis]] (programmed cell death) by releasing specific mitochondrial proteins into the cytoplasm.

---

### Extraction of Energy from Nutrients

Cells extract energy primarily from three dietary macronutrients reacting chemically with oxygen: **carbohydrates** (converted to [[glucose]]), **fats** (converted to [[fatty acids]]), and **proteins** (converted to [[amino acids]]).

#### Stage 1: Cytoplasmic Phase ([[Glycolysis]])
*   Occurs in the cytoplasm.
*   Glucose is converted into pyruvic acid via enzymatic reactions.
*   This anaerobic process yields a very small amount of ATP (accounting for **less than 5%** of the cell's total energy metabolism).

#### Stage 2: Mitochondrial Matrix Phase
*   Pyruvic acid (from carbohydrates), fatty acids (from lipids), and amino acids (from proteins) enter the mitochondrial matrix.
*   These substrates are converted into the intermediary compound **acetyl-coenzyme A** ([[Acetyl-CoA carboxylase|acetyl-CoA]]).
*   Acetyl-CoA undergoes dissolution in a sequence of reactions called the **citric acid cycle** (or Krebs cycle).
*   In this cycle, acetyl-CoA is split into hydrogen atoms and carbon dioxide (which diffuses out of the cell and is eventually exhaled).

#### Stage 3: Mitochondrial Membrane Phase (Oxidative Phosphorylation)
*   Accounts for **95% of ATP formation**.
*   The highly reactive hydrogen atoms generated from the citric acid cycle have their electrons removed, converting them to [[Chemical acid-base buffer systems|hydrogen ions]] (protons).
*   Electrons are passed along the electron transport chain (enzyme complexes I through IV) embedded in the inner mitochondrial membrane.
*   This transfer pumps protons into the intermembrane space, creating a steep electrochemical gradient.
*   **[[Chemiosmotic Mechanism]]:** Protons diffuse back into the matrix through globular protein complexes called **ATP synthetase** (Complex V). 
*   ATP synthetase harnesses the kinetic energy of this proton flow to convert adenosine diphosphate (ADP) into ATP.
*   The terminal event is the combination of hydrogen ions and electrons with oxygen to form water.

> [!warning] Diagram Alert
> Flowchart illustrating energy extraction: Glucose undergoing glycolysis in the cytoplasm to form pyruvic acid -> Entry into the mitochondrial matrix to form Acetyl-CoA -> The Citric Acid cycle producing CO2 and Hydrogen -> The Electron Transport Chain on the inner mitochondrial membrane creating a proton gradient -> ATP Synthetase generating ATP.

---

### Mitochondrial Diseases

Since mitochondria supply energy, genetic defects in their function disproportionately affect organs with the highest metabolic requirements: the **[[central nervous system]] (CNS)**, **skeletal muscle**, and the **liver**.

*   **Clinical Presentation:** Patients typically present with progressive muscle weakness, myopathy, stroke-like episodes, visual or hearing problems, and **[[Metabolic Acidosis|lactic acidosis]]**.
*   **Specific Syndromes:**
    *   **Luft's disease:** A rare condition directly affecting mitochondrial energy transduction.
    *   **Mitochondrial cytopathy syndrome:** Results from abnormalities in mtDNA, manifesting with profound muscle weakness, degenerative brain lesions, and severely elevated blood [[Lactic Acid Formation|lactic acid]] levels.

> **Mnemonic for Organs Affected by Mitochondrial Diseases:**
> **M**itochondria **C**onstantly **L**abor!
> **M** = **M**uscle (Skeletal & Cardiac)
> **C** = **C**NS (Brain)
> **L** = **L**iver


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
