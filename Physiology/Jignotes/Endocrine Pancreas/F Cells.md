---
status: pending
tags: []
subject: Physiology
topic: Endocrine Pancreas
up: 924
---

# F Cells

### Structure and Distribution of F Cells

F cells, also known as **PP cells**, represent a minor but functionally significant cellular population within the [[Islets of Langerhans]] of the endocrine pancreas.

*   **Prevalence:** They constitute approximately **1% to 2%** of the total islet cell mass.
*   **Anatomical Distribution:** While distributed randomly among other islet cells, they are found in relatively large numbers specifically within the **posterior part of the head of the pancreas**.
*   **Embryological Origin:** F-cell-rich islets arise embryologically from the ventral pancreatic bud (in contrast to alpha-cell-rich islets, which arise from the dorsal bud).

> [!warning] Diagram Alert
> Anatomical distribution of the Islets of Langerhans highlighting the concentration of F cells in the posterior head of the pancreas derived from the ventral pancreatic bud

### Secretory Product: Pancreatic Polypeptide

The primary hormone secreted by F cells is [[Pancreatic polypeptide]] (PP).
*   **Chemical Structure:** It is a linear polypeptide containing **36 amino acid residues**.
*   **Terminal Ends:** It is amidated at its carboxyl terminal and ends in [[tyrosine]]. 
*   **Molecular Relatives:** It is structurally and evolutionarily closely related to two other 36-amino acid peptides: polypeptide YY (a gastrointestinal peptide) and neuropeptide Y (found in the brain and autonomic nervous system). 

### Regulation of F Cell Secretion

The secretion of Pancreatic polypeptide is highly dynamic and responds to various metabolic and neural states. It is heavily under cholinergic control (vagal nerve stimulation). 

**Mnemonic to remember factors that *increase* Pancreatic Polypeptide secretion:** 
Think of the **CHEF** cooking a protein meal:
*   **C**holinergic stimulation 
*   **H**ypoglycemia (acute)
*   **E**xercise 
*   **F**asting and **F**ood (specifically, meals containing protein)

| **Stimulators of PP Secretion** | **Inhibitors of PP Secretion** |
| :--- | :--- |
| Protein-containing meals | [[Somatostatin]] |
| Fasting | Intravenous [[glucose]] |
| Exercise | [[Atropine]] (blocks the cholinergic control pathway) |
| Acute [[Hypoglycemia in neonate\|hypoglycemia]] | |
| Cholinergic control (parasympathetic/vagal input)| |

*(Note: Infusions of amino acids like leucine, arginine, and alanine do not directly affect PP secretion, suggesting that the stimulatory effect of a protein meal may be mediated indirectly via neural or other hormonal pathways).*

### Physiological Actions

While the full extent of its physiological actions continues to be elucidated, the primary established function of Pancreatic polypeptide is that it **slows the absorption of food** in humans, ensuring a steady, prolonged transit and assimilation of nutrients rather than a rapid spike.

### Clinical Significance & Applied Physiology

The measurement of Pancreatic polypeptide holds significant diagnostic value in clinical endocrinology:

1.  **Tumor Marker for Islet Cell Tumors:** 
    *   Increased basal secretion of Pancreatic polypeptide is invariably associated with certain tumors of the endocrine pancreas. 
    *   Consequently, an abnormally elevated plasma level of PP serves as a reliable tumor marker for detecting and monitoring these specific neoplasms.
2.  **Indicator of Autonomic Neuropathy:**
    *   Because PP secretion is highly dependent on normal cholinergic innervation, neurologically intact individuals will show a rapid spike in PP levels during acute hypoglycemia. 
    *   A **failure** of plasma PP concentration to rise in response to hypoglycemia strongly suggests a **loss of cholinergic innervation** to the pancreatic islets (e.g., diabetic autonomic neuropathy).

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
