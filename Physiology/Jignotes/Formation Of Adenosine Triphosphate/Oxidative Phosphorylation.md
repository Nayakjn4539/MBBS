---
status: pending
tags: []
subject: Physiology
topic: Formation Of Adenosine Triphosphate
up: 718
---

# Oxidative Phosphorylation

### Overview and Cellular Location
Oxidative phosphorylation is the primary mechanism by which cells extract energy from nutrients. It accounts for approximately 95% of the [[Adenosine triphosphate]] (ATP) formation within the cell. 
*   **Location:** The process occurs exclusively in the [[Mitochondria]], specifically along the Inner Mitochondrial Membrane and within the [[Mitochondria\|Intermembrane space]]. 
*   **Energy Source:** It utilizes the energy released from the oxidation of foodstuffs (carbohydrates, fats, and proteins) that have been converted into Acetyl-coenzyme A and processed through the [[Citric acid cycle]].
*   **Key Intermediates:** Coordinated oxidation-reduction reactions rely on hydrogen acceptors, primarily forming [[NADH]] and FADH2. 

### The Electron Transport Chain (ETC)
The [[Electron transport chain]] consists of five major multimeric enzyme complexes (Complexes I-V) and two mobile electron carriers ([[Coenzyme Q]] and [[Cytochrome c]]). Together, they convert 2-carbon metabolic fragments to [[Carbon Dioxide Transport in Blood|Carbon dioxide]] and Water, releasing energy in the process.

| Complex | Enzyme Name / Function | Role in Proton Pumping |
| :--- | :--- | :--- |
| **[[Complex I]]** | NADH dehydrogenase | Pumps Protons (H+) into the Intermembrane space. |
| **[[Complex II]]** | Succinate dehydrogenase-ubiquinone oxidoreductase | Transfers electrons but **does not** pump protons. |
| **[[Complex III]]**| Ubiquinone-cytochrome c oxidoreductase | Pumps Protons (H+) into the Intermembrane space. |
| **[[Complex IV]]** | Cytochrome c oxidase | Pumps Protons (H+) into the Intermembrane space; reduces Oxygen to Water. |
| **Complex V** | [[ATP synthase]] | Acts as a channel for protons to flow back into the Mitochondrial matrix, harnessing energy to generate ATP. |

> [!warning] Diagram Alert
> cross section of the inner mitochondrial membrane showing enzyme complexes one through five with electron flow and proton pumping creating an electrochemical gradient

### Mechanism of ATP Production (Chemiosmosis)
1. **Electron Transfer:** High-energy electrons from NADH and FADH2 are donated to the enzyme complexes of the Electron transport chain.
2. **Generation of a Proton Gradient:** As electrons are passed sequentially through Complex I, Complex III, and Complex IV, the released energy is used to pump Protons (H+) from the Mitochondrial matrix into the Intermembrane space.
3. **Electrochemical Gradient:** This continuous pumping establishes an Electrochemical proton gradient across the Inner mitochondrial membrane.
4. **ATP Synthesis:** The protons naturally flow down their concentration and electrical gradient back into the matrix. They can only do so by passing through the central pore of Complex V (ATP synthase). The kinetic energy of this proton flow drives the enzymatic conversion of Adenosine diphosphate (ADP) into ATP.

### Genetic Control of the Oxidative Phosphorylation Complexes
The massive enzyme complexes required for Oxidative phosphorylation are unique because they are assembled from protein subunits encoded by two entirely different genomes:
*   **[[Mitochondrial DNA]] (mDNA):** Inherited strictly from the ovum (maternal inheritance). It encodes specific essential subunits (e.g., 7 subunits of Complex I).
*   **Nuclear DNA (nDNA):** Encodes the vast majority of the subunits (e.g., 39 subunits of Complex I). 
*   **Clinical Significance:** Mutations in either mDNA or nDNA can lead to severe Mitochondrial diseases, manifesting predominantly in organs with high metabolic requirements such as the [[Central nervous system]], [[Physiological Anatomy of Skeletal Muscle|Skeletal muscle]], and Liver.

### Mnemonic
To remember the correct order of the specific enzyme complexes in the Electron transport chain:
**N**ever **S**top **U**sing **C**ellular **A**TP!
*   **N** = NADH dehydrogenase (Complex I)
*   **S** = Succinate dehydrogenase (Complex II)
*   **U** = Ubiquinone-cytochrome c oxidoreductase (Complex III)
*   **C** = Cytochrome c oxidase (Complex IV)
*   **A** = ATP synthase (Complex V)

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
