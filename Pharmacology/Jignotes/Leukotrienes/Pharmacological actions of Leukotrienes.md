---
status: pending
tags: []
subject: Pharmacology
topic: Leukotrienes
up: 151
---
### Pharmacological Actions of Leukotrienes

Leukotrienes (LTs) are highly potent, biologically active [[eicosanoids]] derived from [[arachidonic acid]]. They are synthesized primarily in the lungs, white blood cells, and platelets through the [[lipoxygenase pathway]]. 

The synthesis of leukotrienes is catalyzed by the enzyme 5-lipoxygenase (5-LOX), a process that critically requires a membrane-associated transfer protein known as FLAP (five lipoxygenase activating protein). 

> [!warning] Diagram Alert
> Flowchart demonstrating the biosynthesis of leukotrienes from arachidonic acid via 5-lipoxygenase, leading to the generation of LTB4 and the cysteinyl leukotrienes (LTC4, LTD4, LTE4)

#### 1. Actions of Specific Leukotrienes

Leukotrienes are broadly divided into two major classes based on their chemical structure and primary physiological targets.

**A. Leukotriene B4 (LTB4)**
*   **Inflammatory Response:** LTB4 is a highly potent chemotaxin (chemotactic agent). 
*   It primarily functions to attract inflammatory cells, particularly neutrophils and macrophages, to the site of inflammation or tissue injury.

**B. Cysteinyl Leukotrienes (LTC4, LTD4, LTE4)**
*   Historically, this group of leukotrienes was collectively referred to as the Slow reacting substance of anaphylaxis (SRS-A).
*   **Respiratory System:** They are powerful bronchoconstrictors, causing severe and sustained contraction of bronchial smooth muscle. 
*   **Vascular System:** They significantly increase vascular permeability, leading to fluid exudation and localized tissue edema. 

#### 2. Clinical Significance in Pathophysiology

Because of their prominent actions on airway smooth muscle and vascular endothelium, cysteinyl leukotrienes play a pivotal role in the pathophysiology of allergic and respiratory conditions. They are prime mediators in the genesis of [[bronchial asthma]] and [[anaphylaxis]]. 

#### 3. Pharmacological Modulation of Leukotrienes

Given their role in inflammatory and allergic diseases, the leukotriene pathway is a major target for pharmacological intervention, particularly in the management of persistent asthma.

*   **[[5-Lipoxygenase Inhibitors]]:** Drugs like Zileuton directly block the action of the 5-lipoxygenase enzyme. This halts the upstream synthesis of both LTB4 and the cysteinyl leukotrienes. Note that this class of drugs is known to be hepatotoxic.
*   **[[Leukotriene Receptor Antagonists]] (LTRAs):** Drugs such as Montelukast and Zafirlukast act as competitive antagonists at the cysteinyl leukotriene receptor 1 (CysLTr1). By blocking this receptor, they specifically prevent the bronchoconstrictive and edema-promoting effects of LTC4, LTD4, and LTE4.

| Leukotriene Class | Representative Molecules | Primary Pharmacological Actions | Targeted Pharmacotherapy |
| :--- | :--- | :--- | :--- |
| **Chemotactic LTs** | LTB4 | Intense chemotaxis of white blood cells | Zileuton (Synthesis inhibitor) |
| **Cysteinyl LTs (SRS-A)** | LTC4, LTD4, LTE4 | Bronchoconstriction, increased vascular permeability | Montelukast, Zafirlukast (Receptor antagonists) |

> **Mnemonic to remember Leukotriene Actions:**
> *   **LTB**4 is for **B**lood cells (**B**rings neutrophils / chemotaxis).
> *   **LTC**, **LTD**, **LTE** are for **C**onstricting airways, **D**elivering edema (vascular permeability), and **E**xudation.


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
