---
status: pending
tags: []
subject: Pathology
topic: Genetic Disorders
up: 104
---

# Familial Hypercholestolemia

# Familial Hypercholesterolemia

### Definition and Genetics
*   **Inheritance Pattern**: Familial hypercholesterolemia (FH) is an autosomal dominant disorder.
*   **Core Defect**: It is a metabolic disorder characterized by impaired hepatic clearance of [[Low-Density Lipoproteins\|low-density lipoprotein]] ([[Low Density Lipoprotein|LDL]]), which leads to significantly elevated serum [[cholesterol]] levels. 

### Etiology and Pathogenesis
The pathogenesis of familial hypercholesterolemia revolves around genetic mutations that disrupt the normal clearance of plasma LDL by the liver. There are three principal gene mutations implicated in the disease:

1.  **LDL Receptor Gene (LDLR) Mutations**: This is the most common cause, accounting for 80% to 85% of cases. Mutations in this gene result in an inadequate number of functional receptors, preventing the efficient removal of LDL from the blood.
2.  **[[Apolipoproteins|Apolipoprotein B-100]] (ApoB) Mutations**: Accounting for 5% to 10% of cases, this mutation affects ApoB, which serves as the ligand on the LDL particle that binds to the [[High Density Lipoprotein\|LDL receptor]].
3.  **Proprotein Convertase Subtilisin/Kexin Type 9 (PCSK9) Mutations**: Seen in 1% to 2% of cases. The PCSK9 enzyme normally reduces the expression of LDL receptors by downregulating their recycling and promoting their degradation within [[lysosomes]]. Mutations that increase the activity of this enzyme result in a severe reduction of available LDL receptors.

> [!warning] Diagram Alert
> flowchart showing the normal metabolism and cellular uptake of LDL particles by the liver, highlighting the specific points of defect caused by LDLR, ApoB, and PCSK9 mutations

### Classification of LDL Receptor Mutations
The molecular genetics of familial hypercholesterolemia is highly complex, with over 2000 mutations identified in the LDL receptor gene (including insertions, deletions, missense, and nonsense mutations). These mutations are grouped into distinct classes based on the functional abnormality of the mutant protein:

| Mutation Class | Primary Defect | Pathophysiologic Mechanism |
| :--- | :--- | :--- |
| **Class I** | Synthesis | Complete failure of receptor synthesis within the [[endoplasmic reticulum]]. |
| **Class II** | Transport | Defective transport of the receptor from the endoplasmic reticulum to the [[Golgi apparatus]]. |
| **Class III** | Binding | The receptor successfully reaches the cell surface but fails to bind apoprotein ligands. |
| **Class IV** | Clustering | Receptors successfully bind LDL but fail to cluster into coated pits for cellular internalization. |
| **Class V** | Recycling | Defect in the recycling of the receptor from endosomes back to the cell membrane. |
| **Class VI** | Targeting | The initial targeting of the receptor to the basolateral membrane fails to occur. |

### Clinical Consequences
*   **[[Hypercholesterolemia]]**: Inadequate clearance of LDL leads to profound elevations in serum cholesterol.
*   **Premature [[Atherosclerosis]]**: Elevated cholesterol gives rise to early and accelerated atherosclerotic plaque formation.
*   **Cardiovascular Events**: Patients face a greatly increased risk of premature [[Myocardial Infarction)|myocardial infarction]] and other ischemic events.
*   **[[Xanthomas]]**: Intracellular accumulation of cholesterol within [[macrophages]] can produce tumorous masses known as xanthomas, which typically present in the subepithelial connective tissue of the skin and within tendons.

### Mnemonic
To remember important [[Autosomal Dominant]] conditions (including Familial hypercholesterolemia):
**He Has A Very DOMINANT Father**
*   **He**: [[Huntington's disease]] / [[Hereditary spherocytosis]]
*   **Has**: Hypercholesterolemia (Familial)
*   **A**: [[Achondroplasia]] / [[Autosomal Dominant Polycystic Kidney Disease]]
*   **Very**: [[Von Willebrand disease]] / Von Hippel Lindau syndrome
*   **DOMINANT**: Dystrophia myotonica / [[Osteogenesis Imperfecta]]
*   **Father**: [[Familial adenomatous polyposis]] / Familial hypercholesterolemia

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
