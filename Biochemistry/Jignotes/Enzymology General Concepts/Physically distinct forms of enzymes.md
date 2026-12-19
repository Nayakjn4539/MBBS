---
status: pending
tags: []
subject: Biochemistry
topic: Enzymology General Concepts
up: 109
---

# Physically distinct forms of enzymes

### Definition and Concept
[[Enzyme|Isoenzymes]] (or Isozymes) are physically distinct molecular forms of the same enzyme that catalyze the same biochemical reaction. Even though they perform the identical catalytic function, they arise from different genetic, structural, or post-translational modifications.

*   **True Isoenzymes:** Produced by different genes (e.g., Salivary amylase and [[Pancreatic amylase]]).
*   **Subunit Variations:** Formed by the combination of different polypeptide subunits (e.g., [[Lactate dehydrogenase]]).
*   **Post-translational Modifications:** Due to variations in added functional groups, like carbohydrate content (e.g., [[Alkaline phosphatase]]).

### Key Differentiating Properties of Isoenzymes
While they act on the same substrate to produce the same product, isoenzymes exhibit distinct physical and chemical characteristics:
1.  **Electrophoretic mobility:** They migrate at different speeds during[[Biochemistry/Jignotes/Plasma Proteins/Electrophoresis]]] due to differences in their net charge.
2.  **[[Enzymes#Enzyme Kinetics|Enzyme Kinetics]]:** They possess different affinity for the substrate, meaning different $K_m$ and $V_{max}$ values (e.g., [[Glycolysis|Glucokinase]] has a high $K_m$, while [[Hexokinase]] has a low $K_m$).
3.  **Tissue Localization:** Specific forms are concentrated in specific organs, making them excellent diagnostic markers for tissue damage.
4.  **Cofactor Requirements:** Variations in the need for coenzymes (e.g., Mitochondrial isocitrate dehydrogenase is $NAD^+$ dependent, while the cytoplasmic form is $NADP^+$ dependent).
5.  **Susceptibility to Inhibitors:** Different sensitivities to chemical inhibitors or heat (e.g., Tartrate-labile acid phosphatase vs. stable forms).
6.  **Immunological Properties:** They react differently with specific antibodies.

> [!warning] Diagram Alert
> Electrophoretic separation pattern of different isoenzyme bands showing relative migration speeds from the cathode to the anode

---

### Major Clinically Important Isoenzymes

#### 1. Lactate Dehydrogenase (LDH)
LDH is a tetrameric enzyme made of four subunits. The subunits can be either **H (Heart)** or **M (Muscle)** types. The combination of these subunits yields 5 distinct isoenzymes.

| Isoenzyme | Subunit Composition | Primary Tissue Localization | Clinical Significance | Electrophoretic Mobility |
| :--- | :--- | :--- | :--- | :--- |
| **LDH-1** | $H_4$ | Heart, [[Red Cells\|Erythrocytes]] | Elevated in Myocardial Infarction | Fastest (closest to anode) |
| **LDH-2** | $H_3M_1$ | Heart, Erythrocytes | Normal serum predominant | Faster |
| **LDH-3** | $H_2M_2$ | Brain, Kidney | Elevated in [[Leukemia]] | Intermediate |
| **LDH-4** | $H_1M_3$ | Liver, Skeletal Muscle | - | Slower |
| **LDH-5** | $M_4$ | Liver, Skeletal Muscle | Elevated in Hepatic disease | Slowest |

*Diagnostic Pearl (The "Flipped Pattern"):* In a healthy individual, serum LDH-2 > LDH-1. Following a Myocardial Infarction, the damaged heart muscle releases high amounts of LDH-1, making LDH-1 > LDH-2. This is known as the **Flipped Pattern**.

> **Mnemonic for LDH Migration:**
> *"1 Heart beats fast, 5 Muscles move slow!"* 
> (LDH-1 is found in the heart and is the fastest migrating; LDH-5 is in the muscle/liver and is the slowest).

#### 2. [[Creatine Kinase]] (CK / CPK)
CK is a dimeric enzyme composed of two subunits: **M (Muscle)** and **B (Brain)**. This yields 3 distinct isoenzymes.

| Isoenzyme | Subunit Composition | Tissue Localization | Clinical Significance |
| :--- | :--- | :--- | :--- |
| **CK-1** | BB | Brain | Elevated in CNS damage |
| **CK-2** | MB | Heart | Earliest specific marker for Myocardial Infarction |
| **CK-3** | MM | Skeletal Muscle | Elevated in [[Muscular Dystrophy]] |

> **Mnemonic for CK Isoenzymes:**
> *"1 Brain, 2 Hearts, 3 Muscles"*
> (CK-1 = BB [Brain], CK-2 = MB [Heart], CK-3 = MM [Muscle]).

#### 3. Alkaline Phosphatase (ALP)
ALP is a monomeric enzyme. Its isoenzymes are not due to different subunits but result from differences in carbohydrate content (specifically varying amounts of sialic acid residues).
*   **$\alpha_1$-ALP:** Biliary ALP (elevated in [[Post-Hepatic Jaundice|Obstructive Jaundice]])
*   **$\alpha_2$-heat labile ALP:** Hepatic ALP (liver diseases)
*   **$\alpha_2$-heat stable ALP:** Placental ALP (normal in pregnancy, but if found in cancers, it's called the Regan isoenzyme)
*   **Pre-$\beta$ ALP:** Bone ALP (elevated in [[Rickets]], [[Paget's Disease of Bone|Paget's disease]], highly heat labile)
*   **$\gamma$-ALP:** Intestinal ALP

#### 4. [[Acid Phosphatase]] (ACP)
Used traditionally for evaluating prostate health.
*   **Prostatic acid phosphatase:** Inherently **tartrate-labile** (inhibited by tartrate). Highly elevated in Prostate cancer.
*   **Erythrocytic acid phosphatase:** Found in RBCs, **tartrate-stable**.

#### 5. Hexokinase vs. Glucokinase
These two enzymes catalyze the exact same reaction (phosphorylation of glucose to Glucose-6-phosphate) but act as isoenzymes tailored to their respective tissue functions:
*   **Hexokinase:** Found in most tissues. Has a **low $K_m$** (high affinity for glucose), ensuring tissues get glucose even when blood levels are low. Inhibited by its own product ([[Feedback inhibition]]).
*   **Glucokinase (Hexokinase IV):** Found in the Liver and Pancreatic beta cells. Has a **high $K_m$** (low affinity for glucose), acting as a glucose sensor that only kicks into gear when blood glucose is abundantly high (after meals). Not inhibited by Glucose-6-phosphate.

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
