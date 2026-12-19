---
status: pending
tags: []
subject: Pathology
topic: Cell Injury
up: 18
Date: 2026-09-05
Time: 22:23
video link:
---
# Reversible Cell Injury

Reversible cell injury refers to the early stages of cellular damage where functional and morphological alterations can return to their normal baseline state if the damaging stimulus is removed. At this stage, the injury has not yet progressed to severe membrane damage or nuclear dissolution, which are the hallmarks of irreversible cell injury and [[Tissue Necrosis|necrosis]].

#### Pathogenesis and Biochemical Mechanisms
The most common cause of cell injury is [[hypoxia]] (commonly due to [[Acute Limb ischemia|ischemia]]), which directly targets the [[mitochondria]] and disrupts energy production. 

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of reversible cell injury starting from hypoxia, leading to ATP depletion, and branching into Na+/K+ pump failure, anaerobic glycolysis, and ribosomal detachment
```mermaid
flowchart TD
    %% Inducing Factors & Primary Mitochondrial Changes
    A[Causes / Inducing Factors<br>Hypoxia, Ischemia, Toxins, Radiation] --> B[Mitochondrial Dysfunction]
    B --> C[Decreased Oxidative Phosphorylation]
    C --> D[ATP Depletion]

    %% Protective Stress Response Pathway
    C -->|Hypoxic Stress| HIF[Activation of HIF-1]
    HIF -->|Stimulates glycolysis & survival pathways| D

    %% Branching Pathways of Reversible Injury
    D --> E1[Ion Pump Failure]
    D --> E2[Switch to Anaerobic Glycolysis]
    D --> E3[Endoplasmic Reticulum Swelling]

    %% Branch 1 Details: Na+/K+ & Ca2+ Pump Failure
    E1 --> F1[Failure of Na+/K+ ATPase & Ca2+ Pumps]
    F1 --> G1[Influx of Na+, Ca2+, and H2O<br>Efflux of K+]
    G1 --> H1[Cellular Swelling & Organelle Swelling<br>Hydropic Change / Vacuolar Degeneration]
    H1 --> I1[Formation of Myelin Figures]

    %% Branch 2 Details: Anaerobic Glycolysis
    E2 --> F2[Accelerated Glycolysis & Glycogen Depletion]
    F2 --> G2[Accumulation of Lactic Acid & Inorganic Phosphates]
    G2 --> H2[Lactic Acidosis<br>Decreased Intracellular pH]
    H2 --> I2[Clumping of Nuclear Chromatin]

    %% Branch 3 Details: Ribosomal Detachment
    E3 --> F3[Dilation of Rough Endoplasmic Reticulum RER]
    F3 --> G3[Detachment of Ribosomes & Polysomes]
    G3 --> H3[Decreased Protein Syntheis & Increased Lipid Accumulation]

    %% Recovery and Cellular Repair Phase
    I1 --> J[Removal of Injurious Stimulus]
    I2 --> J
    H3 --> J

    J --> K[Cell Repair & Recovery]
    K -->|Chaperones: HSP60 & HSP70| L[Restoration of Protein Folding]
    K -->|Ubiquitin-Proteasome System| M[Degradation of Damaged Proteins]
    L --> N[Re-establishment of Homeostasis]
    M --> N
```

The sequence of events following an injurious stimulus is primarily driven by the depletion of [[Adenosine Triphosphate]] (ATP):

*   **Decreased Oxidative Phosphorylation:** Hypoxia impairs [[Oxidative Phosphorylation|oxidative phosphorylation]] in the mitochondria, causing a rapid and severe drop in intracellular Adenosine Triphosphate.
*   **Failure of the Na+/K+ ATPase pump:** Normally, this energy-dependent pump keeps intracellular sodium low and potassium high. 
    *   *Consequence:* With low ATP, sodium and water rush into the cell while potassium leaks out. This leads to massive cellular swelling, swelling of the [[endoplasmic reticulum]] (ER), loss of [[microvilli]], and the formation of surface blebs.
*   **Switch to [[Anaerobic Glycolysis]]:** The cell attempts to generate ATP without oxygen by rapidly depleting [[glycogen]] stores.
    *   *Consequence:* This metabolic shift leads to the accumulation of [[Lactic Acid Formation|lactic acid]], which drastically lowers the intracellular pH. The acidic environment causes chromatin clumping in the [[nucleus]].
*   **Detachment of Ribosomes:** The swelling of the rough endoplasmic reticulum causes [[ribosomes]] to detach.
    *   *Consequence:* This results in decreased protein synthesis, which impairs the creation of lipid transport proteins, ultimately leading to lipid accumulation (fatty change) inside the cell.

> **Mnemonic:** 
> To remember the effects of ATP depletion in reversible injury, think of the cell becoming **S.A.D.**
> *   **S**odium pump fails $\rightarrow$ **S**welling
> *   **A**naerobic glycolysis $\rightarrow$ **A**cidic pH (chromatin clumping)
> *   **D**etached ribosomes $\rightarrow$ **D**ecreased protein synthesis (fatty change)

#### Morphological Features

Morphologic changes in reversible cell injury can be observed at the gross, microscopic, and ultrastructural levels. The two main recognizable patterns under a light microscope are cellular swelling and fatty change.

##### 1. Cellular Swelling (Hydropic Change)
This is the ==first and most common manifestation== of almost all forms of cell injury.
*   **Gross Appearance:** The affected organ increases in weight, feels firm, and shows marked pallor due to compression of the tissue capillary beds by the swollen cells.
*   **Light Microscopy:** The cells are enlarged with pale cytoplasm. Small, clear vacuoles appear within the cytoplasm, representing distended and pinched-off segments of the endoplasmic reticulum. This pattern is frequently referred to as hydropic change or vacuolar degeneration.

##### 2. Fatty Change (Steatosis)
Occurs mainly in organs actively involved in lipid metabolism, such as the liver and the [[heart]].
*   **Gross Appearance:** The organ (e.g., liver) appears enlarged, yellow, and greasy.
*   **Light Microscopy:** Manifests as the appearance of clear, lipid-filled vacuoles within the cytoplasm. Special stains like ==Sudan Black or Oil Red O== on frozen sections are required to confirm the presence of fat.

##### 3. Ultrastructural (Electron Microscopy) Changes
When examined under an electron microscope, several organelle-specific alterations are visible:
*   **Plasma Membrane:** Shows distortion, blunting, and loss of microvilli, along with the formation of surface blebs.
*   **Mitochondria:** Exhibits mild to moderate swelling and the appearance of small, *amorphous densities*. *(Note: Large, flocculent densities are a sign of irreversible injury).*
*   **Endoplasmic Reticulum:** Dilation of the ER with detachment of ribosomes and dissociation of polysomes.
*   **Nucleus:** Demonstrates clumping of nuclear chromatin along the nuclear membrane.
*   **Cytoplasm:** Development of myelin figures, which are whorled phospholipid masses derived from damaged cellular membranes. They are present in both reversible and irreversible injury, but become more prominent in necrosis.

#### Comparing Normal, Reversible, and Irreversible States

| Feature               | Normal Cell | Reversible Injury                             | Irreversible Injury (Necrosis)                 |
| :-------------------- | :---------- | :-------------------------------------------- | :--------------------------------------------- |
| **ATP Levels**        | Normal      | Markedly Decreased                            | Completely Depleted                            |
| **Plasma Membrane**   | Intact      | Intact, but with blebs and loss of microvilli | Ruptured/Fragmented                            |
| **Mitochondria**      | Normal      | Swollen, *small* amorphous densities          | Severely swollen, *large* flocculent densities |
| **Nucleus**           | Normal      | Chromatin clumping                            | Pyknosis, Karyorrhexis, Karyolysis             |
| **Inflammation**      | Absent      | Absent                                        | Present                                        |
| **Protein Synthesis** | Normal      | Decreased (detached ribosomes)                | Ceased                                         |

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
