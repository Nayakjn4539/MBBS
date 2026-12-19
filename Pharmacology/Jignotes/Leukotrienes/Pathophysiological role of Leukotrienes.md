---
status: pending
tags: []
subject: Pharmacology
topic: Leukotrienes
up: 152
---

# Pathophysiological role of Leukotrienes

### Overview of Leukotrienes
Leukotrienes are potent lipid mediators derived from [[arachidonic acid]] metabolism. They are part of the broader family of [[eicosanoids]] and play a central role in regulating the body's inflammatory and allergic responses. Unlike [[prostaglandins]] which are generated via the [[cyclooxygenase pathway]], leukotrienes are synthesized via the 5-lipoxygenase pathway. 

> [!warning] Diagram Alert
> flowchart showing the synthesis of leukotrienes from arachidonic acid via the 5-lipoxygenase pathway, indicating the sites of action of zileuton and leukotriene receptor antagonists

### Classification and Synthesis
The synthesis of leukotrienes occurs predominantly in [[Functions of Blood\|leukocytes]] (including [[Leukocyte Classification#Neutrophils|neutrophils]], [[Neutrophil Structure and Function|eosinophils]], [[basophils]], and [[macrophages]]) and mast cells. The process requires the enzyme 5-lipoxygenase and the membrane-associated 5-lipoxygenase-activating protein (FLAP).

Based on their structure and function, they are divided into two main groups:
1. **LTB4**: A potent pro-inflammatory chemoattractant.
2. **Cysteinyl leukotrienes (CysLTs)**: Includes LTC4, LTD4, and LTE4. These contain an amino acid/peptide moiety and were historically collectively referred to as the **slow-reacting substance of anaphylaxis** (**SRS-A**).

---

### Receptors
Leukotrienes exert their biological effects by binding to specific [[G Proteins\|G protein-coupled receptors]] ([[G Proteins|GPCRs]]) on target cells:
*   **BLT receptors** (BLT1 receptor and BLT2 receptor): High affinity for LTB4.
*   **CysLT receptors** (CysLT1 receptor and CysLT2 receptor): High affinity for cysteinyl leukotrienes.

---

### Pathophysiological Roles

#### 1. Inflammation and Immune Response
*   **Chemotaxis and Leukocyte Activation**: LTB4 is one of the most powerful known chemotaxins. It recruits neutrophils, [[monocytes]], and eosinophils to sites of tissue injury or infection.
*   **Cellular Adhesion and Degranulation**: LTB4 upregulates integrin expression on leukocytes, promoting their adhesion to the vascular endothelium (diapedesis). It also triggers degranulation and the release of [[reactive oxygen species]] (ROS) and [[Lysosomes#Lysosomal Enzymes|lysosomal enzymes]], contributing to tissue damage in chronic inflammatory states.
*   **Cytokine Release**: Leukotrienes regulate [[macrophage activation]] and stimulate the secretion of pro-inflammatory [[Cytokines|cytokines]].

#### 2. Respiratory System (Asthma and Allergic Rhinitis)
The cysteinyl leukotrienes are the primary mediators in the pathophysiology of [[bronchial asthma]] and allergic airway disease:
*   **Intense Bronchoconstriction**: CysLTs are 100 to 1,000 times more potent than [[histamine]] in contracting bronchial smooth muscle. They mediate both acute and sustained bronchospasm.
*   **Increased Vascular Permeability**: They induce separation of [[Mechanisms maintining Fluidity of Blood|endothelial cells]] in post-capillary venules, leading to plasma exudation and severe mucosal edema in the airways.
*   **Mucus Hypersecretion**: They directly stimulate goblet cells, leading to the overproduction of thick, viscous mucus that plugs the airways.
*   **Airway Hyperreactivity and Remodeling**: Chronic exposure promotes eosinophil infiltration and proliferation of airway smooth muscle cells, leading to structural airway changes.

#### 3. Cardiovascular and Hemodynamic Effects
*   **Myocardial Depression**: CysLTs can cause a negative inotropic effect, reducing cardiac contractility.
*   **Coronary Vasoconstriction**: They induce constriction of the coronary arteries, which can compromise myocardial oxygen supply.
*   **Anaphylaxis and Shock**: Massive systemic release of cysteinyl leukotrienes contributes significantly to the cardiovascular collapse, [[Postural Hypotension|hypotension]], and fluid extravasation seen in acute anaphylactic shock.

---

### Summary of Leukotriene Functions

| Leukotriene Class | Primary Receptors | Major Producing Cells | Key Pathophysiological Effects |
| :--- | :--- | :--- | :--- |
| **LTB4** | BLT1, BLT2 | Neutrophils, Macrophages | Potent chemotaxis, leukocyte adhesion, superoxide release, degranulation |
| **Cysteinyl leukotrienes** (LTC4, LTD4, LTE4) | CysLT1, CysLT2 | Mast cells, Eosinophils, Basophils | Bronchoconstriction, vascular permeability (edema), mucus hypersecretion, coronary vasoconstriction |

---

### Pharmacological Interventions (Therapeutic Targeting)
Because of their extensive role in asthma and inflammation, the leukotriene pathway is a major target for pharmacology:

1. **[[5-Lipoxygenase Inhibitors]]**:
    *   *Drug*: **Zileuton**
    *   *Mechanism*: Directly inhibits the 5-lipoxygenase enzyme, blocking the synthesis of all leukotrienes (LTB4 and CysLTs). Used in the prophylaxis of bronchial asthma.
2. **[[Leukotriene Receptor Antagonists]] (LTRAs)**:
    *   *Drugs*: **Montelukast**, **Zafirlukast**, **Pranlukast**
    *   *Mechanism*: Selectively and competitively block the **CysLT1 receptor**. They prevent bronchoconstriction, mucosal edema, and mucus secretion induced by LTC4, LTD4, and LTE4. Widely used as add-on therapy or alternative first-line agents in mild-to-moderate [[asthma]] and [[allergic rhinitis]].

> **Mnemonic to remember Leukotriene functions:**
> **"B is for Blood cells; C, D, E are for Constriction & Edema"**
> *   LT**B**4 recruits **B**lood cells (Chemotaxis of neutrophils/macrophages).
> *   LT**C**4, LT**D**4, LT**E**4 cause broncho**C**onstriction, **D**yspnea, and **E**dema.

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
