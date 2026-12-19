---
status: pending
tags: []
subject: Biochemistry
topic: Metabolic Pathways Of Glucose
up: 321
---

# Phosphorylase Kinase

### Overview and Primary Function
Phosphorylase kinase is a vital regulatory enzyme in the pathway of [[glycogenolysis]] (glycogen degradation). Its primary function is to catalyze the phosphorylation of the inactive glycogen phosphorylase b, converting it into the fully active glycogen phosphorylase a. This crucial step triggers the cleavage of [[glycogen]] to release glucose 1-phosphate, providing energy during fasting or muscle exertion. 

> [!warning] Diagram Alert
> Biochemical cascade showing the activation of phosphorylase kinase by PKA and Calcium, leading to the activation of glycogen phosphorylase and glycogen breakdown

### Structure and Activation Mechanism
Phosphorylase kinase is uniquely structured to respond to multiple cellular signals. It exists in both inactive ('b' form) and active ('a' form) states and requires specific modifications to function maximally. 

*   **Calmodulin Subunit:** The $\gamma$-subunit of phosphorylase kinase is a [[calmodulin]]-type protein. This subunit acts as a calcium sensor, allowing the enzyme to be directly responsive to intracellular [[calcium]] levels.
*   **Dual Activation:** The enzyme requires both **phosphorylation** (covalent modification) and **calcium binding** (allosteric activation) to achieve maximum catalytic activity.

### Hormonal and Allosteric Regulation
The regulation of phosphorylase kinase ensures that glycogen is broken down only when the body has an active demand for [[glucose]] or energy.

#### 1. Hormonal Regulation (Covalent Modification)
*   **Fasting/Stress State (Activation):** 
    *   [[Glucagon]] (in the liver) and [[epinephrine]] (in the liver and skeletal muscle) bind to specific [[G Proteins|G protein-coupled receptors]] on the cell membrane.
    *   This stimulates adenylate cyclase, raising intracellular levels of [[cyclic AMP]] (cAMP).
    *   Elevated cAMP activates protein kinase A (PKA).
    *   PKA phosphorylates the inactive phosphorylase kinase b, converting it to the active phosphorylase kinase a.
*   **Well-Fed State (Deactivation):** 
    *   [[Insulin]] activates protein phosphatase-1 (PP1).
    *   PP1 removes the phosphate group from active phosphorylase kinase, reverting it to its inactive form and halting glycogenolysis.

#### 2. Allosteric Regulation (Calcium-Mediated)
*   **In Skeletal Muscle:** During vigorous exercise, neuronal stimulation causes the release of calcium ($Ca^{2+}$) from the [[Release of Calcium Ions by Sarcoplasmic Reticulum|sarcoplasmic reticulum]]. The $Ca^{2+}$ directly binds to the calmodulin subunit of phosphorylase kinase, allosterically activating even the unphosphorylated 'b' form of the enzyme to rapidly supply energy for muscle contraction.
*   **In Liver:** Epinephrine binding to $\alpha$-adrenergic receptors can also trigger a release of intracellular $Ca^{2+}$, which further activates hepatic phosphorylase kinase.

### Summary of Regulators

| Regulatory Molecule | Action on Phosphorylase Kinase | Physiological State | Target Tissue |
| :--- | :--- | :--- | :--- |
| **Protein Kinase A (PKA)** | Activates (via phosphorylation) | Fasting, Stress, Exercise | Liver, Muscle |
| **Calcium ($Ca^{2+}$)** | Activates (via calmodulin binding) | Muscle Contraction | Liver, Muscle |
| **Protein Phosphatase-1 (PP1)** | Inhibits (via dephosphorylation) | Well-fed state (Insulin) | Liver, Muscle |

### Clinical Significance
Deficiencies in the enzymes of glycogen metabolism lead to a group of metabolic disorders known as [[Glycogen Storage Diseases]] (GSD).

*   **Glycogen Storage Disease Type VIII (also classified as Type IX in some texts):** 
    *   **Defect:** Inherited deficiency of liver phosphorylase kinase.
    *   **Clinical Presentation:** Leads to the accumulation of normal-structured glycogen in the liver. It presents as mild fasting [[Hypoglycemia in neonate|hypoglycemia]], [[Chronic Liver Disease|hepatomegaly]] (enlarged liver), and growth retardation. 
    *   **Prognosis:** Often less severe than [[Von Gierke disease]] (Type I GSD) because [[gluconeogenesis]] remains intact and the condition frequently improves or resolves with age.

***

**Mnemonic to Remember the Activation Cascade:**
**E**very **G**ood **P**rofessor **P**hosphorylates **G**lycogen:
*   **E**pinephrine / **G**lucagon
*   **P**rotein Kinase A (PKA)
*   **P**hosphorylase Kinase
*   **G**lycogen Phosphorylase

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
