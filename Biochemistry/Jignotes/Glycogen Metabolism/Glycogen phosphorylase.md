---
status: pending
tags: []
subject: Biochemistry
topic: Glycogen Metabolism
up: 333
---

### Glycogen Phosphorylase

Glycogen phosphorylase is the key rate-limiting enzyme of [[glycogenolysis]] (the degradation of stored [[glycogen]]). It catalyzes the sequential phosphorolytic cleavage of $\alpha(1\rightarrow4)$ glycosidic bonds at the nonreducing ends of glycogen chains, releasing glucose 1-phosphate.

#### Mechanism of Action
*   **Reaction:** The enzyme uses inorganic phosphate (Pi) to cleave the $\alpha(1\rightarrow4)$ glycosidic bonds. This process is known as phosphorolysis. 
*   **Coenzyme Requirement:** It requires pyridoxal phosphate (PLP), a derivative of [[vitamin B6]], as an essential prosthetic group for its catalytic activity.
*   **Limit of Action:** Glycogen phosphorylase cannot cleave the $\alpha(1\rightarrow6)$ branching points of glycogen. Its activity stops exactly four glucosyl residues before a branch point, leaving behind a highly branched structure known as a limit dextrin. 
*   Further degradation requires the dual actions of the [[debranching enzyme]] ($\alpha(1\rightarrow4)\rightarrow\alpha(1\rightarrow4)$ glucantransferase and $\alpha(1\rightarrow6)$ glucosidase).

> [!warning] Diagram Alert
> flowchart showing the sequential action of glycogen phosphorylase and debranching enzyme on a branched glycogen molecule yielding glucose 1-phosphate and free glucose

---

### Regulation of Glycogen Phosphorylase

The enzyme is regulated via both covalent modification and allosteric effectors to meet the energy and metabolic demands of the body. It exists in tissue-specific isozymes: muscle phosphorylase and liver phosphorylase.

#### 1. Covalent Modification
Glycogen phosphorylase is regulated by reversible phosphorylation:
*   **Active Form:** Phosphorylase a (Phosphorylated state).
*   **Inactive Form:** Phosphorylase b (Dephosphorylated state).

*Mnemonic:* **Phosphorylase a** is **A**ctive!

The interconversion is mediated by two opposing enzymes:
*   **Activation:** Catalyzed by [[phosphorylase kinase]], which adds a phosphate group to turn phosphorylase b into phosphorylase a.
*   **Inactivation:** Catalyzed by protein phosphatase-1 (PP1), which removes the phosphate group to return the enzyme to its inactive form.

#### 2. Hormonal Regulation
Hormones dictate the covalent modification based on the fed or fasting state:

*   **During Fasting/Stress (Activates Glycogenolysis):**
    *   [[Glucagon]] (acts strictly on the liver) and [[epinephrine]] (acts on both liver and muscle) bind to specific [[G Proteins|G protein-coupled receptors]].
    *   This activates adenylate cyclase, raising intracellular [[Adenylyl Cyclase-cAMP System|cAMP]] levels.
    *   Elevated cAMP activates protein kinase A (PKA).
    *   PKA phosphorylates and activates phosphorylase kinase, which in turn phosphorylates glycogen phosphorylase to its active "a" form, thereby stimulating glycogen degradation.
*   **During Well-Fed State (Inhibits Glycogenolysis):**
    *   [[Insulin]] activates phosphodiesterase, which breaks down cAMP to 5'AMP, removing the activation signal.
    *   Insulin also stimulates protein phosphatase-1, which rapidly dephosphorylates and inactivates glycogen phosphorylase.

#### 3. Allosteric Regulation
Allosteric effectors respond to the immediate intracellular energy and substrate levels, differing significantly between muscle and liver tissues.

| Effector Type | Liver Phosphorylase | Muscle Phosphorylase |
| :--- | :--- | :--- |
| **Allosteric Activators** | None (covalent activation dominates) | **[[Adenosine monophosphate\|AMP]]** (signals low energy / extreme anoxia) <br> **[[Calcium]] ($Ca^{2+}$)** (released during muscle contraction; binds the [[calmodulin]] subunit of phosphorylase kinase) |
| **Allosteric Inhibitors** | **Glucose 6-phosphate** <br> **[[Adenosine Triphosphate\|ATP]]** <br> **Free [[glucose]]** (acts as a glucose sensor) | **Glucose 6-phosphate** <br> **ATP** |

---

### Pathology: [[Glycogen Storage Diseases]] (GSDs)

Defects in the genes encoding glycogen phosphorylase isozymes lead to severe metabolic diseases characterized by abnormal accumulation of normal-structured glycogen in specific tissues. 

| Disease Name | Enzyme Defect | Primary Tissue Affected | Key Clinical Features |
| :--- | :--- | :--- | :--- |
| **McArdle's Disease** (Type V GSD) | Muscle phosphorylase (Myophosphorylase) | Skeletal Muscle | - Exercise intolerance, muscle cramps, weakness.<br>- **"Second wind" phenomenon**.<br>- Myoglobinuria (burgundy-colored urine) post-exercise.<br>- **No rise in blood lactate** during ischemic exercise.<br>- Normal blood sugar levels. |
| **Hers' Disease** (Type VI GSD) | Liver phosphorylase | Liver | - Mild to moderate fasting hypoglycemia.<br>- Marked hepatomegaly.<br>- Mild acidosis and ketosis.<br>- Milder presentation compared to [[von Gierke Disease\|Von Gierke's disease]]. |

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
