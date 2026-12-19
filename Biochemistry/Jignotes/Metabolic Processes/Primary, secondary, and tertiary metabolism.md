---
status: pending
tags: []
subject: Biochemistry
topic: Metabolic Processes
up: 11
---
# Primary, secondary, and tertiary metabolism

### Overview of Metabolic Stages

The degradation of energy-rich foodstuffs occurs sequentially in three highly coordinated stages to extract chemical energy. These sequential phases ensure that complex dietary nutrients are systematically broken down to yield maximum energy in the form of [[Adenosine Triphosphate|ATP]].

> [!warning] Diagram Alert
> Flowchart illustrating the three stages of metabolism, starting from macromolecule digestion in the gastrointestinal tract, leading to intermediary metabolism, and ending with the electron transport chain in the mitochondria

### 1. Primary Metabolism (Stage I)

**Primary metabolism** is the initial stage of nutrient degradation, primarily involving the mechanical and enzymatic breakdown of food. 

*   **Alternative Name:** Digestion.
*   **Location:** Occurs primarily within the lumen of the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]]. 
*   **Process:** Complex dietary macromolecules are hydrolyzed into their fundamental, absorbable monomeric units.
    *   **[[Carbohydrates]]** (e.g., starch, glycogen) are broken down into simple [[monosaccharides]] like [[glucose]].
    *   **[[Protein|Proteins]]** are cleaved by proteolytic enzymes into individual [[amino acids]].
    *   **[[Lipids]]** (fats) are hydrolyzed into [[fatty acids]] and [[glycerol]].
*   **Energy Yield:** This stage does not yield any usable energy; rather, it prepares the nutrients for cellular absorption.

### 2. Secondary Metabolism (Stage II)

Once absorbed into the bloodstream, the monomeric units enter the cells and undergo **secondary metabolism**. 

*   **Alternative Name:** Intermediary metabolism or Preparatory stage.
*   **Location:** Takes place within the [[cytoplasm]] and the [[mitochondria]] of the cells.
*   **Process:** The small absorbed molecules are further catabolized into smaller, common intermediate metabolites (such as [[Acetyl-CoA carboxylase|acetyl-CoA]]) and ultimately oxidized to carbon dioxide.
*   **Key Pathways:** Involves pathways such as [[glycolysis]], [[beta-oxidation]] of fatty acids, and the final common oxidative pathway, the [[citric acid cycle]].
*   **End Products:** The primary goal of this stage is the generation of high-energy reducing equivalents, specifically **[[NADH]]** and **FADH2**. A minimal amount of ATP is also generated here through substrate-level phosphorylation.

### 3. Tertiary Metabolism (Stage III)

The final, energy-harvesting phase of catabolism is **tertiary metabolism**. 

*   **Alternative Name:** Cellular respiration, Internal respiration, or the Oxidative stage.
*   **Location:** Occurs strictly within the [[ATP Synthase|inner mitochondrial membrane]].
*   **Process:** The reducing equivalents (NADH and FADH2) generated during secondary metabolism donate their electrons to the [[electron transport chain]] (ETC). 
*   **End Products:** As electrons flow through the ETC, they are ultimately accepted by oxygen, which is reduced to water. The massive amount of energy released during this electron transfer is trapped and conserved by synthesizing ATP via [[Oxidative Phosphorylation|oxidative phosphorylation]].

---

### Summary Table of Metabolic Stages

| Stage | Alternative Name | Cellular / Anatomical Location | Key Process | Primary End Products |
| :--- | :--- | :--- | :--- | :--- |
| **Primary Metabolism** | Digestion | Gastrointestinal tract | Hydrolysis of macromolecules into monomers | Monosaccharides, Amino acids, Fatty acids |
| **Secondary Metabolism** | Intermediary metabolism | Cytoplasm and Mitochondria | Oxidation of monomers and generation of reducing equivalents | NADH, FADH2, Carbon dioxide |
| **Tertiary Metabolism** | Cellular respiration | Inner mitochondrial membrane | Electron transfer and ATP synthesis | ATP, Water |

---

### 🧠 **Mnemonic to Remember the Stages of Metabolism**
To easily recall the sequence and function of the three metabolic stages, remember:
**"Polymers Supply Tremendous Energy"**
*   **P** = **P**rimary Metabolism (Breaks down **P**olymers into monomers).
*   **S** = **S**econdary Metabolism (**S**trips electrons to make reducing equivalents like NADH).
*   **T** = **T**ertiary Metabolism (**T**erminal electron transfer to make ATP).
*   **E** = **E**nergy (**E**nd goal is ATP production!).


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
