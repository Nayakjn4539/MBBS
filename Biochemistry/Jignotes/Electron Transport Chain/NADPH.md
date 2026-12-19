---
status: pending
tags: []
subject: Biochemistry
topic: Electron Transport Chain
up: 283
---

# NADPH

### Overview of NADPH

Nicotinamide adenine dinucleotide phosphate (NADPH) is a crucial electron-carrying coenzyme utilized throughout cellular metabolism. It differs structurally from [[NADH]] only by the presence of an additional phosphate group on one of its ribose units. This seemingly small structural difference allows it to interact with specific enzymes and fulfill an entirely different metabolic role within the cell.

### NADPH vs. NADH in the Context of the Electron Transport Chain

While both are electron carriers, their cellular roles and relationships with the Electron Transport Chain (ETC) are fundamentally opposite:

| Feature | NADH | NADPH |
| :--- | :--- | :--- |
| **Primary Role** | Catabolic reactions (energy generation). | Anabolic reactions (reductive biosynthesis) and detoxification. |
| **Relation to ETC** | Enters the Electron Transport Chain to generate [[Adenosine Triphosphate\|ATP]] via [[Oxidative Phosphorylation\|oxidative phosphorylation]]. | **Does not** enter the Electron Transport Chain and **does not** generate ATP. |
| **Cellular Ratio** | High NAD+/NADH ratio (~1000:1) favoring oxidative catabolism. | Low NADP+/NADPH ratio (~0.1) favoring reductive biosynthesis. |
| **Metabolic Pathway** | Generated heavily in [[glycolysis]] and the [[Citric Acid Cycle\|TCA cycle]]. | Generated primarily in the [[Hexose monophosphate shunt]] (HMP shunt). |

### Sources of NADPH Generation

The production of NADPH primarily occurs in the cytosol. The major reactions generating NADPH include:

1.  **Hexose Monophosphate Shunt (Pentose Phosphate Pathway):** The major source of NADPH for the body.
    *   Catalyzed by **[[Glucose-6-phosphate dehydrogenase]]**.
    *   Catalyzed by **6-phosphogluconate dehydrogenase**.
    *   *Note:* 6 molecules of glucose entering this pathway generate 12 molecules of NADPH.
2.  **Malic Enzyme (NADP Malate Dehydrogenase):** Converts malate to [[pyruvate]].
3.  **Cytoplasmic Isocitrate Dehydrogenase:** Alternative cytosolic source.

> [!warning] Diagram Alert
> Flowchart illustrating the generation of NADPH via the pentose phosphate pathway and its utilization in reductive biosynthesis, glutathione reduction, and cytochrome P450 system

### Metabolic Functions of NADPH

Because it carries high-energy electrons, NADPH is strictly used for reactions requiring reducing equivalents. 

*   **Reductive Biosynthesis:** NADPH provides the reducing equivalents necessary for the synthesis of energy-rich and structural molecules:
    *   De novo synthesis of [[fatty acids]].
    *   Synthesis of [[cholesterol]].
    *   Synthesis of [[steroid hormones]] in the placenta, [[ovaries]], testes, and [[adrenal cortex]].
*   **Antioxidant Defense System:** NADPH is required by [[Red Cells|erythrocytes]] and other cells for the reduction of [[Hydrogen Peroxide as Disinfectant\|hydrogen peroxide]].
    *   It serves as the electron donor for **[[glutathione reductase]]** to convert oxidized [[glutathione]] (G-S-S-G) back to its reduced form (G-SH).
    *   Reduced glutathione is then used by glutathione peroxidase to neutralize hydrogen peroxide into water, preventing membrane damage.
*   **Detoxification via [[Cytochrome P450]] System:** 
    *   Provides reducing equivalents for the mitochondrial cytochrome P450 monooxygenase system (needed for steroid and bile acid synthesis).
    *   Used in the microsomal system of the liver to detoxify foreign compounds (xenobiotics) such as drugs and environmental pollutants.
*   **[[Respiratory Burst|Respiratory Burst]] (Phagocytosis):** 
    *   Used by phagocytes (e.g., [[macrophages]], [[Leukocyte Classification#Neutrophils|neutrophils]]) to eliminate invading microorganisms. 
    *   **NADPH oxidase** uses electrons from NADPH to convert molecular oxygen ($O_2$) into toxic **superoxide radicals** ($O_2^-$), which are bacteriocidal.
*   **Synthesis of [[Nitric Oxide]]:**
    *   NADPH is an essential cofactor for **Nitric oxide synthase** (NOS) to convert [[arginine]] and oxygen into nitric oxide (NO).
    *   Nitric oxide acts as a potent vasodilator, neurotransmitter, and macrophage bactericidal agent.
*   **Other Reductase Enzymes:**
    *   Used by folate reductase (converting [[Folate|folate]] to tetrahydrofolate).
    *   Used in the reduction of methemoglobin back to functional [[hemoglobin]].

### Easy Mnemonic for NADPH Functions

Remember the acronym **"NADPH"** to recall its major physiological roles:
*   **N** - **N**itric oxide synthesis (via NOS)
*   **A** - **A**ntioxidant role (regenerating reduced glutathione)
*   **D** - **D**etoxification (via Cytochrome P450)
*   **P** - **P**hagocytosis (Respiratory burst via NADPH oxidase)
*   **H** - **H**ydroxylations and **H**ormone/Lipid synthesis (steroids, fatty acids, cholesterol)

### Clinical Correlations

#### 1. [[Glucose-6-Phosphate Dehydrogenase Deficiency]] (G6PD Deficiency)
*   **Pathophysiology:** An X-linked recessive genetic defect causing an impairment in NADPH production via the [[Energetics of HMP Shunt Pathway|Pentose phosphate pathway]].
*   **Consequences:** Because erythrocytes lack mitochondria, they depend entirely on the HMP shunt for NADPH. Without NADPH, they cannot regenerate reduced glutathione. Upon exposure to oxidative stress (e.g., antimalarial drugs like primaquine, sulfa drugs, fava beans, or severe infections), reactive oxygen species accumulate.
*   **Presentation:** This results in membrane damage and severe hemolytic anemia.

#### 2[[Chronic Granulomatous Disease]]]] (CGD)
*   **Pathophysiology:** Caused by a rare genetic defect in the enzyme **NADPH oxidase** within phagocytes.
*   **Consequences:** macrophages and neutrophils cannot utilize NADPH to generate superoxide radicals (respiratory burst).
*   **Presentation:** Patients suffer from severe, persistent, and recurrent bacterial and fungal infections, often presenting with granuloma formation.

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
