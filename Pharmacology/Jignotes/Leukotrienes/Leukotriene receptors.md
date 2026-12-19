---
status: pending
tags: []
subject: Pharmacology
topic: Leukotrienes
up: 150
---

### Leukotriene Receptors

Leukotriene receptors are specific cell surface receptors that bind leukotrienes (LTs), which are potent pro-inflammatory lipid mediators derived from [[arachidonic acid]] via the [[lipoxygenase pathway]]. These receptors are vital in mediating inflammatory responses, particularly in the airways and vascular systems.

Leukotriene receptors belong to the family of [[G Proteins|G protein-coupled receptors]] (GPCRs). They are classified into two major subclasses based on their specific endogenous ligands: the cysteinyl leukotrienes ($LTC_4$, $LTD_4$, $LTE_4$) and leukotriene B4 ($LTB_4$).

> [!warning] Diagram Alert
> Flowchart illustrating the arachidonic acid metabolism pathway via 5-lipoxygenase (5-LOX), showing the generation of LTB4, LTC4, LTD4, and LTE4, and their subsequent binding to BLT and CysLT receptors

#### 1. Cysteinyl Leukotriene Receptors (CysLT Receptors)
These receptors bind the cysteinyl leukotrienes ($LTC_4$, $LTD_4$, and $LTE_4$), a group of mediators that historically constituted the slow-reacting substance of anaphylaxis (SRS-A). 

*   **CysLT1 Receptor (CysLTr1):** 
    *   **Primary Ligand:** $LTD_4$ (highest affinity), followed by $LTC_4$ and $LTE_4$.
    *   **Location:** Predominantly expressed in airway smooth muscle cells, [[macrophages]], [[Neutrophil Structure and Function|eosinophils]], and [[Mechanisms maintining Fluidity of Blood|endothelial cells]].
    *   **Functions:** Mediates profound bronchoconstriction, increased vascular permeability (leading to edema), and mucus hypersecretion. 
*   **CysLT2 Receptor (CysLTr2):**
    *   **Primary Ligand:** Equal affinity for $LTC_4$ and $LTD_4$.
    *   **Location:** Found in pulmonary vascular smooth muscle, cardiac Purkinje cells, and the brain.
    *   **Functions:** Plays a role in vascular permeability and tissue fibrosis, though its specific clinical implications are less defined compared to CysLT1.

#### 2. Leukotriene B4 Receptors (BLT Receptors)
These receptors specifically bind $LTB_4$, which is a potent chemotaxin (chemoattractant).

*   **BLT1 Receptor:**
    *   **Location:** Exclusively expressed on [[Functions of Blood|leukocytes]], including [[Leukocyte Classification#Neutrophils|neutrophils]], eosinophils, and macrophages.
    *   **Functions:** Mediates the potent chemotaxis of white blood cells to sites of inflammation and promotes granulocyte migration.
*   **BLT2 Receptor:**
    *   **Location:** Ubiquitously expressed across various tissues (spleen, liver, intestine).
    *   **Functions:** Has a lower affinity for $LTB_4$ and mediates broader, less localized inflammatory responses.

---

### Pharmacological Targeting of Leukotriene Receptors

The modulation of leukotriene receptors, particularly the CysLT1 receptor, is a major therapeutic strategy in the management of allergic and respiratory conditions.

#### CysLT1 Receptor Antagonists (LTRAs)
These agents competitively block the activation of the CysLT1 receptor by cysteinyl leukotrienes, effectively halting the downstream inflammatory cascade.

*   **Examples:** Montelukast, Zafirlukast.
*   **Mechanism of Action:** Selectively and reversibly antagonize the **CysLT1 receptor**, preventing $LTC_4$, $LTD_4$, and $LTE_4$ from inducing smooth muscle contraction and vascular leakage.
*   **Clinical Indications:**
    *   **[[Bronchial asthma]]:** Used for maintenance therapy to decrease inflammation, reduce mucus formation, and decrease bronchial smooth muscle hyperreactivity.
    *   **[[Allergic rhinitis]]:** Affords symptomatic relief from nasal congestion and rhinorrhea.
*   **Key Advantage:** Orally active and widely used as add-on therapy or alternatives to inhaled corticosteroids for mild to moderate asthma.

*(Note: Zileuton also modulates the leukotriene system but acts as a 5-lipoxygenase inhibitor preventing the synthesis of all leukotrienes, rather than acting as a receptor antagonist.)*

---

### Summary of Leukotriene Receptors & Pharmacology

| Receptor Type | Primary Endogenous Ligands | Major Physiological Effects | Clinical Antagonists |
| :--- | :--- | :--- | :--- |
| **CysLT1** | $LTD_4$ > $LTC_4$ > $LTE_4$ | Bronchoconstriction, increased vascular permeability, mucus secretion | Montelukast, Zafirlukast |
| **CysLT2** | $LTC_4$ = $LTD_4$ | Inflammation, vascular permeability | None currently in standard clinical use |
| **BLT1** | $LTB_4$ | Leukocyte chemotaxis, granulocyte migration | Investigational drugs |
| **BLT2** | $LTB_4$ (low affinity) | General inflammatory signaling | Investigational drugs |

> **Mnemonic for CysLT1 Antagonists:**
> **"LUKAST helps you breathe fast"**
> **LUKAST** drugs (Montelukast, Zafirlukast) are **L**e**UK**otriene **A**ntagonists that reverse bronchoconstriction to help asthmatics breathe.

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
