---
status: pending
tags: []
subject: Pharmacology
topic: Hormones Affecting Calcium Balance
up: 330
---

# Regulation of Calcium and Phosphorus Homeostasis

### Overview of [[Calcium]] and [[Phosphorus]] Homeostasis

Calcium and Phosphorus are vital intracellular and extracellular minerals. Their homeostasis is heavily interconnected and precisely regulated by a network of hormones to maintain physiological functions such as Muscular Excitation-Contraction Coupling, Nerve Excitability, Blood Coagulation, and Bone Mineralization. 

*   **Total Body Content:** An average adult contains 1-1.5 kg of Calcium. Approximately 98-99% is stored in Bones and Teeth as crystalline Hydroxyapatite.
*   **Normal Plasma Calcium Level:** 9-11 mg/dL.
*   **Forms of Calcium in Plasma:** 
    *   **Ionized (50%):** The physiologically active form.
    *   **Protein-bound (40%):** Chiefly bound to [[Albumin]].
    *   **Complexed (10%):** Bound to [[Citrate]], [[Phosphate]], and Carbonate.

### Primary Regulatory Hormones

The plasma concentrations of these minerals are strictly regulated by three primary hormones, alongside the recently recognized Fibroblast Growth Factor 23. 

#### 1. Parathormone (PTH)
Secreted by the [[Parathyroid Glands]] in response to [[Hypocalcemia]] (sensed by the G-protein coupled Calcium-Sensing Receptor or CaSR). Its main objective is to rapidly increase plasma Calcium levels.

*   **Action on Bone:** PTH does not act directly on [[Osteoclasts]]. It binds to receptors on [[Osteoblasts]], stimulating them to secrete RANKL (Receptor Activator of Nuclear factor Kappa-B Ligand). RANKL binds to RANK on Osteoclast Precursors, promoting their differentiation into mature Osteoclasts, which increases [[Bone Resorption]] and releases Calcium and Phosphorus into the blood.
*   **Action on [[Kidney]]:** 
    *   Increases Calcium reabsorption in the [[Distal Convoluted Tubule]].
    *   *Decreases* tubular reabsorption of Phosphorus, promoting its excretion (phosphaturia) to prevent calcium-phosphate precipitation in the blood.
    *   Stimulates the enzyme 1Î±-Hydroxylase, enhancing the conversion of inactive [[Vitamin D]] to its active form, [[1,25-Dihydroxycholecalciferol|Calcitriol]].
*   **Action on Intestine:** Has no direct effect, but indirectly increases Calcium and Phosphorus absorption by stimulating the renal production of Calcitriol.

#### 2. Calcitriol (1,25-dihydroxycholecalciferol / Active Vitamin D)
Synthesized from [[Cholecalciferol]] via the Liver (forming Calcifediol) and ultimately the Kidneys (forming Calcitriol). 

*   **Action on Intestine:** This is its most prominent action. It enters the Intestinal Mucosal Cells, binds to the Vitamin D Receptor (VDR), and stimulates the synthesis of Calbindin (a calcium-binding protein) and calcium channels, markedly enhancing Calcium and Phosphorus absorption.
*   **Action on Bone:** Like PTH, it induces RANKL in Osteoblasts to mobilize Calcium. However, by maintaining adequate plasma Calcium and Phosphorus levels, it indirectly facilitates vital Bone Mineralization and induces proteins like [[Physiology of Bone Formation and Remodeling|Osteocalcin]].
*   **Action on Kidney:** Enhances tubular reabsorption of both Calcium and Phosphorus.

#### 3. [[Calcitonin]]
A peptide hormone secreted by the [[Parafollicular Cells]] (C-cells) of the [[Thyroid Gland]] in response to [[Hypercalcemia]]. It acts as a physiological antagonist to PTH.

*   **Action on Bone:** Directly inhibits Osteoclasts, rapidly reducing Bone Resorption and preventing Calcium release.
*   **Action on Kidney:** Decreases the reabsorption of both Calcium and Phosphorus, increasing their excretion in the urine.

#### 4. Fibroblast Growth Factor 23 (FGF23)
A protein produced mainly by [[Osteocytes]] and Osteoblasts in the bone that plays a critical role in Phosphorus metabolism.
*   **Action:** It stimulates the excretion of Phosphorus by the Kidneys and directly inhibits the renal production of Calcitriol (1,25(OH)2D3). 

---

### Secondary Regulators

Several other hormones influence calcium and phosphorus handling to a lesser degree or in a more chronic fashion:
*   **[[Glucocorticoids]]:** Decrease intestinal Calcium absorption and increase renal excretion, potentially leading to [[Osteoporosis]] over time.
*   **[[Growth Hormone]]:** Increases intestinal Calcium absorption and bone turnover.
*   **[[Estrogens]] and [[Androgens]]:** Prevent bone loss by promoting Osteoblast survival and inducing Osteoclast apoptosis. 
*   **[[Thyroid Hormones]]:** Chronic excess can lead to increased Bone Resorption and Hypercalcemia.

---

> [!warning] Diagram Alert
> flowchart showing the feedback loop of low serum calcium stimulating the parathyroid gland to release PTH, which then acts on bone, kidney, and intestine (via vitamin D) to restore normal calcium levels

### Summary of Major Hormonal Effects

| Hormone | Effect on Bone | Effect on Kidneys | Effect on Intestines | Net Effect on Serum Levels |
| :--- | :--- | :--- | :--- | :--- |
| **Parathormone** | â†‘ Bone Resorption | â†‘ Calcium reabsorption <br> â†“ Phosphorus reabsorption | â†‘ Calcium absorption (indirectly via Calcitriol) | â†‘ Serum Calcium <br> â†“ Serum Phosphorus |
| **Calcitriol** | â†‘ Bone Resorption (helps remodeling) | â†‘ Calcium reabsorption <br> â†‘ Phosphorus reabsorption | â†‘ Calcium absorption <br> â†‘ Phosphorus absorption | â†‘ Serum Calcium <br> â†‘ Serum Phosphorus |
| **Calcitonin** | â†“ Bone Resorption | â†“ Calcium reabsorption <br> â†“ Phosphorus reabsorption | No major direct effect | â†“ Serum Calcium <br> â†“ Serum Phosphorus |

---
**Mnemonics to Remember Hormone Actions:**
*   **PTH** = **P**uts **T**he calcium **H**igh (Increases serum calcium). Alternatively: **P**hosphate **T**rashing **H**ormone (promotes renal excretion of phosphate).
*   **Calci-TON-in** = **TON**es down the calcium (Decreases serum calcium).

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
