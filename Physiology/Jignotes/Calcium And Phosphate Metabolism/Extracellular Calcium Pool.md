---
status: pending
tags: []
subject: Physiology
topic: Calcium And Phosphate Metabolism
up: 938
---

# Extracellular Calcium Pool

The [[extracellular fluid]] (ECF) contains a highly regulated pool of calcium that is vital for multiple physiological processes, including [[excitation-contraction coupling]], blood coagulation, neurotransmitter release, and maintenance of the [[resting membrane potential]].

#### Total Body Calcium Distribution
The human body contains approximately 1000 to 1100 g of calcium, which is distributed across three major compartments:
1.  **Bone and Teeth:** ~99% of total body calcium (serves as the primary reservoir).
2.  **Intracellular Fluid (ICF):** ~1% of total body calcium.
3.  **Extracellular Fluid (ECF):** ~0.1% of total body calcium (contains approximately 1300 mg of calcium).

#### Forms of Calcium in Plasma
The normal plasma calcium concentration is strictly maintained around **9.4 to 10.2 mg/dL** (approximately 2.4 to 2.5 mmol/L or 5 mEq/L). Calcium in the plasma exists in three distinct forms. 

*Mnemonic to remember the forms of plasma calcium:* **I P**refer **C**alcium! (**I**onized, **P**rotein-bound, **C**omplexed)

| Form of Calcium | Percentage | Diffusibility | Physiological Activity | Description |
| :--- | :--- | :--- | :--- | :--- |
| **Ionized Calcium (Free Ca++)** | 50% | Diffusible | Active | The physiologically active form; strictly regulated by hormones and responsible for all cellular actions of calcium. |
| **Protein-bound Calcium** | 40% | Nondiffusible | Inactive | Bound primarily to [[plasma proteins]] like [[albumin]]. Cannot cross capillary membranes. |
| **Complexed Calcium** | 10% | Diffusible | Inactive | Bound to small plasma anions such as [[phosphate]], bicarbonate, [[citrate]], and sulfate. |

#### Calcium Turnover and Exchange
The 1300 mg extracellular calcium pool is highly dynamic and is constantly exchanging with the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]], kidneys, and bone.

> [!warning] Diagram Alert
> Flowchart illustrating the daily calcium exchange between the ECF, intestine, bone, and kidneys

*   **Gastrointestinal Tract:**
    *   *Daily Intake:* ~1000 mg/day.
    *   *Absorption:* ~350 mg/day is absorbed into the ECF (facilitated by [[Vitamins (Fat Soluble - A, D, E, K)|calcitriol]]).
    *   *Secretion:* ~250 mg/day is secreted back into the intestinal lumen.
    *   *Net Excretion:* ~900 mg/day is lost in the feces.
*   **Kidneys:**
    *   *Filtration:* ~9980 mg/day is filtered at the glomerulus.
    *   *Reabsorption:* ~9880 mg/day is reabsorbed in the renal tubules.
    *   *Net Excretion:* ~100 mg/day is lost in the urine.
*   **Bone:**
    *   *Deposition:* ~500 mg/day is deposited into the bone by [[osteoblasts]].
    *   *Resorption:* ~500 mg/day is resorbed back into the ECF by [[osteoclasts]].

#### Factors Influencing the Extracellular Calcium Pool

**1. Acid-Base Balance (pH of Blood)**
The binding of calcium to albumin is highly dependent on blood pH. Hydrogen ions (H+) and calcium ions (Ca++) compete for the same negatively charged binding sites on the albumin molecule.

*   **Acidemia (Acidosis):** Increased H+ concentration causes more H+ to bind to albumin, displacing Ca++. This *increases* the fraction of ionized calcium.
*   **Alkalemia (Alkalosis):** Decreased H+ concentration frees up binding sites on albumin, allowing more Ca++ to bind. This *decreases* the fraction of ionized calcium.
    *   *Clinical Correlation:* Respiratory alkalosis triggered by hyperventilation can lead to an acute drop in ionized calcium, presenting as [[hypocalcemic tetany]] (characterized by carpopedal spasm or Chvostek's sign).

> [!warning] Diagram Alert
> Schematic showing the competitive binding of hydrogen and calcium ions to albumin during acidemia and alkalemia

**2. Plasma Protein Concentration**
Since 40% of plasma calcium is bound to proteins, alterations in total plasma protein levels (specifically albumin) will change the total plasma calcium concentration without necessarily changing the physiologically active ionized calcium level.
*   **Hypoalbuminemia:** Decreases *total* calcium but *ionized* calcium generally remains normal (as long as hormonal regulation is intact).
*   **Hyperalbuminemia:** Increases *total* calcium, but again, *ionized* calcium remains stable.

#### Hormonal Regulation of the Extracellular Pool
The ECF calcium pool is tightly defended by a feedback system involving three principal hormones targeting the bone, kidneys, and gut:
*   **[[Parathyroid Hormone]] (PTH):** Secreted by the [[parathyroid glands]] in response to [[hypocalcemia]]. It raises ECF calcium by stimulating [[bone resorption]], enhancing renal calcium reabsorption, and promoting the synthesis of active Vitamin D.
*   **Calcitriol (1,25-dihydroxycholecalciferol):** The active form of [[Vitamin D]]. It profoundly increases the intestinal absorption of calcium via the upregulation of calbindin and luminal calcium channels.
*   **[[Calcitonin]]:** Secreted by the [[parafollicular cells]] of the [[thyroid gland]] in response to [[hypercalcemia]]. It lowers ECF calcium primarily by inhibiting osteoclast activity, though its overall physiological role in humans is minor compared to PTH.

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
