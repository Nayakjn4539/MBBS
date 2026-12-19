---
status: pending
tags: []
subject: Biochemistry
topic: Transport Mechanisms
up: 51
---

# Endocytosis

### Definition and Overview
Endocytosis is a highly specialized active transport mechanism where the [[plasma membrane]] invaginates to engulf extracellular macromolecules, fluids, and particles, bringing them into the cell within a membrane-bound intracellular vesicle. This process requires energy (ATP) and is crucial for nutrient uptake, immune defense, and signal transduction.

> [!warning] Diagram Alert
> flowchart showing the invagination of the plasma membrane to form an intracellular vesicle during endocytosis

### Types of Endocytosis
The process of endocytosis is broadly categorized into three major types based on the nature of the internalized material and the specific mechanism used:

1.  **[[Phagocytosis]] (Cell Eating):** Engulfment of large solid particles, such as bacteria or cellular debris. Primarily performed by specialized immune cells like [[macrophages]] and [[Leukocyte Classification#Neutrophils|neutrophils]].
2.  **Pinocytosis (Cell Drinking):** Non-specific uptake of extracellular fluids and dissolved solutes.
3.  **[[Receptor-Mediated Endocytosis]]:** Highly specific uptake of target molecules triggered by ligand binding to specific membrane receptors.
4.  **Caveolae-Mediated Endocytosis (Potocytosis):** A specialized form of receptor-mediated uptake utilizing flask-shaped membrane invaginations called [[caveolae]]. 

#### Comparison of Endocytosis Types

| Feature | Phagocytosis | Pinocytosis | Receptor-Mediated Endocytosis |
| :--- | :--- | :--- | :--- |
| **Primary Target** | Large particles, pathogens, cellular debris | Extracellular fluid, dissolved solutes | Specific ligands (e.g., [[Low Density Lipoprotein\|LDL]], hormones) |
| **Specificity** | Non-specific or receptor-triggered | Non-specific | Highly specific |
| **Vesicle Formed** | Phagosome | Pinocytotic vesicle | Clathrin-coated vesicle |
| **Cell Types** | Macrophages, neutrophils | Most eukaryotic cells | Most eukaryotic cells |

### Receptor-Mediated Endocytosis
This is the most clinically relevant form of endocytosis for the uptake of specific nutrients, such as the internalization of LDL (Low-Density Lipoprotein) particles.

**Mechanism and Key Proteins:**
*   **Ligand Binding:** The target molecule (e.g., LDL) binds to its specific membrane receptor (e.g., [[High Density Lipoprotein|LDL receptor]]) on the cell surface.
*   **Pit Formation:** The receptor-ligand complexes cluster in specialized regions of the membrane known as **clathrin-coated pits**.
*   **Vesicle Budding:** The membrane invaginates. The protein **dynamin** (which possesses inherent GTPase activity) coils around the neck of the invaginating pit and pinches it off from the plasma membrane.
*   **Uncoating and Fusion:** The newly formed vesicle loses its clathrin coat and fuses with an [[Endocytosis|early endosome]]. 
*   **Processing:** Within the acidic environment of the endosome, the ligand often dissociates from the receptor. The receptor may be recycled back to the cell surface, while the ligand is usually transferred to a lysosome for enzymatic degradation (e.g., releasing free [[cholesterol]] and [[amino acids]] from LDL).

> [!warning] Diagram Alert
> process of receptor mediated endocytosis showing clathrin coated pits and dynamin pinching off the vesicle

### Caveolae-Mediated Endocytosis (Potocytosis)
Certain molecules and infectious agents bypass the clathrin pathway and enter cells via caveolae (small, cholesterol-rich invaginations of the plasma membrane). This process is specifically known as **potocytosis**.

*   **Clinical Significance (Viral Entry):** Many prominent viruses exploit this pathway to gain entry into the host cell by attaching to their specific receptors located within the caveolae.

> **Mnemonic for Viruses utilizing Potocytosis:**
> **"P-H-I-P"** (Think: Viruses take a **PHIP** through the caveolae)
> *   **P** = [[Poliovirus]]
> *   **H** = Hepatitis B virus
> *   **I** = [[Influenza virus]]
> *   **P** = [[HIV  AIDS|HIV]] (Human Immunodeficiency Virus)

### Clinical Applications & Pathology

*   **[[Familial Hypercholesterolemia]] (Type IIa Hyperlipoproteinemia):** A genetic defect in the synthesis, transport, or function of the LDL receptor prevents the receptor-mediated endocytosis of LDL particles. This leads to severely elevated plasma cholesterol levels, premature [[atherosclerosis]], and the formation of [[xanthomas]].
*   **[[Paroxysmal Nocturnal Hemoglobinuria]]:** While related to GPI anchors, understanding membrane dynamics and endocytosis is critical here, as defects in membrane-anchored proteins leave red blood cells susceptible to complement-mediated lysis.
*   **Lysosomal Storage Diseases:** Defects in the subsequent lysosomal degradation of endocytosed materials lead to accumulation disorders, such as [[Gaucher disease]] (accumulation of glucocerebroside) or I-cell disease (defect in targeting enzymes to the lysosome).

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
