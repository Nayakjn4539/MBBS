---
status: pending
tags: []
subject: Biochemistry
topic: Metabolic Pathways Of Glucose
up: 299
---

# 2,3-bisphosphoglycerate

### 2,3-Bisphosphoglycerate (2,3-BPG) and the Rapoport-Luebering Cycle

2,3-bisphosphoglycerate (2,3-BPG), previously known as 2,3-diphosphoglycerate (2,3-DPG), is a highly concentrated metabolic intermediate in [[Red Cells|erythrocytes]] (red blood cells). It is synthesized through a specialized branch of [[glycolysis]] known as the [[Rapoport-Luebering cycle]] (or 2,3-BPG shunt). 

#### Synthesis and Degradation (The Shunt Pathway)
In most cells, glycolysis proceeds directly from 1,3-bisphosphoglycerate (1,3-BPG) to 3-phosphoglycerate via the enzyme phosphoglycerate kinase, producing [[Adenosine Triphosphate|ATP]]. However, in mature erythrocytes, approximately 10% of glucose is shunted through an alternative route:
*   **Synthesis:** The enzyme bisphosphoglycerate mutase catalyzes the conversion of a portion of 1,3-bisphosphoglycerate into 2,3-bisphosphoglycerate.
*   **Degradation:** 2,3-BPG is subsequently hydrolyzed by 2,3-bisphosphoglycerate phosphatase (often part of the same bifunctional enzyme complex) into 3-phosphoglycerate.
*   **Re-entry:** The resulting 3-phosphoglycerate re-enters the standard glycolytic pathway.

> [!warning] Diagram Alert
> flowchart showing the rapoport-luebering cycle branching off from 1,3-bisphosphoglycerate in glycolysis and rejoining at 3-phosphoglycerate

#### Energetics of the Rapoport-Luebering Cycle
The standard glycolytic pathway normally generates 2 ATP molecules per molecule of glucose during the phosphoglycerate kinase step via substrate-level phosphorylation. 
*   When glucose is metabolized through the Rapoport-Luebering cycle, this ATP-generating step is bypassed.
*   Because 2 ATPs are consumed early in glycolysis (by [[hexokinase]] and phosphofructokinase-1) and only 2 ATPs are produced later (by pyruvate kinase), the net ATP yield for glucose molecules shunted through this pathway is **zero**. 

| Feature | Standard Glycolysis | Rapoport-Luebering Cycle |
| :--- | :--- | :--- |
| **Intermediate** | 1,3-bisphosphoglycerate | 2,3-bisphosphoglycerate |
| **Enzyme utilized** | Phosphoglycerate kinase | Bisphosphoglycerate mutase |
| **Net ATP yield/glucose** | 2 ATP | 0 ATP |

#### Physiological Function: Oxygen Delivery
The primary biological role of 2,3-bisphosphoglycerate is to regulate the oxygen affinity of [[hemoglobin]]. 
*   **Binding Mechanism:** One molecule of 2,3-BPG binds into the central cavity of the deoxyhemoglobin tetramer. 
*   **Structural Interaction:** It forms salt bridges (ionic bonds) with the positively charged terminal amino groups of the beta globin chains. Specifically, it interacts with the amino acids [[Valine]], [[Lysine]], and [[Histidine]].
*   **Conformational Shift:** By cross-linking the beta chains, 2,3-BPG stabilizes the taut/tense (T) state of hemoglobin (the deoxygenated form). 
*   **Result:** This interaction shifts the [[oxygen dissociation curve]] to the right, significantly decreasing the oxygen affinity of hemoglobin and thereby promoting the release/unloading of oxygen to the peripheral tissues.

> **Mnemonic:** To remember the key amino acids on the beta globin chains that bind 2,3-BPG, remember **H**emoglobin **V**ery **L**oosely binds oxygen! (**H**istidine, **V**aline, **L**ysine)

#### Clinical Correlates and Variations

Changes in the concentration of 2,3-BPG occur in various physiological and pathological states to modulate tissue oxygenation.

*   **Adaptation to Hypoxia:** In conditions characterized by low oxygen availability—such as exposure to high altitude, chronic lung disease, or [[Definition and Classification of Anemia|anemia]]—RBCs adaptively increase the synthesis of 2,3-BPG. This compensatory right-shift in the oxygen dissociation curve ensures adequate oxygen delivery to tissues despite lower blood oxygen content.
*   **Fetal Hemoglobin (HbF):** Normal adult hemoglobin (HbA) contains two alpha and two beta chains, whereas [[Types of Hemoglobin|fetal hemoglobin]] (HbF) contains two alpha and two gamma globin chains. Because γ-chains lack some of the positively charged amino acids found in β-chains, HbF has a significantly lower affinity for 2,3-BPG. Consequently, HbF has a *higher* oxygen affinity than HbA, facilitating efficient oxygen transfer from the maternal circulation to the fetus across the placenta.
*   **Metabolic Acidosis:** A drop in blood pH reduces 2,3-BPG levels in erythrocytes. The low pH inhibits phosphofructokinase-1 (slowing glycolysis) and activates 2,3-bisphosphoglycerate phosphatase, resulting in decreased 2,3-BPG and potentially impairing oxygen unloading.

##### Glycolytic Enzyme Deficiencies and 2,3-BPG
Deficiencies in erythrocyte glycolytic enzymes alter the concentrations of upstream and downstream intermediates, significantly impacting 2,3-BPG levels and oxygen affinity.

| Enzyme Deficiency | Effect on 2,3-BPG Level | Effect on Hemoglobin O2 Affinity | Oxygen Unloading to Tissues |
| :--- | :--- | :--- | :--- |
| **[[Abnormalities is Red cell glycolysis\|Pyruvate kinase deficiency]]** | Increased (due to intermediate backup) | Decreased (Right shift) | Increased / Enhanced, |
| **Hexokinase deficiency** | Decreased (due to reduced pathway flux) | Increased (Left shift) | Decreased / Impaired |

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
