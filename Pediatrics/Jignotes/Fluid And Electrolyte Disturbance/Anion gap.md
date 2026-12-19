---
status: pending
tags: []
subject: Pediatrics
topic: Fluid And Electrolyte Disturbance
up: 64
---
### Anion Gap

**Definition**
The anion gap is a calculated value used in the evaluation of [[metabolic acidosis]] to determine its underlying etiology. In order to achieve electrochemical balance in the body, the total number of negatively charged ions (anions) must equal the total number of positively charged ions (cations) in the plasma.

**Formula**
The calculation relies on the most abundant and routinely measured electrolytes:
**Anion gap = (Naâº) âˆ’ (Clâ» + HCOâ‚ƒâ»)**

**Normal Values**
The normal anion gap typically ranges from **8 to 16 mEq/L** (some references state 8 to 12 mEq/L).

> [!warning] Diagram Alert
> bar graph illustrating measured vs unmeasured cations and anions in the plasma, showing the normal anion gap segment

### Pathophysiology
*   **Measured Ions**: The primary measured cation is [[sodium]] (Naâº). The primary measured anions are chloride (Clâ») and bicarbonate (HCOâ‚ƒâ»).
*   **Unmeasured Ions**: Unmeasured anions include phosphates, sulfates, organic acids, and [[Protein|proteins]] (primarily [[albumin]]). 
*   Because the concentration of unmeasured anions normally exceeds the concentration of unmeasured cations, there is a physiological "gap" when only measured ions are calculated.

---

### Classification of Metabolic Acidosis

Evaluating the anion gap is the critical first step in classifying the causes of metabolic acidosis.

#### 1. Elevated Anion Gap Metabolic Acidosis (HAGMA)
This occurs when a strong acid (inorganic, organic, or exogenous) is added to the body. The [[Chemical acid-base buffer systems|hydrogen ions]] are buffered by and deplete the plasma bicarbonate, while the accompanying unmeasured acid anion accumulates, increasing the anion gap proportionally to the fall in bicarbonate.

**Causes:**
*   **Increased acid production/accumulation**: [[Hospital Infection Control\|Sepsis]], [[shock]] (resulting in lactic acidosis), [[inborn errors of metabolism]].
*   **Ketoacidosis**: [[Diabetic ketoacidosis]], [[starvation]].
*   **Failure of acid excretion**: [[Acute kidney injury]], [[chronic kidney disease]] (where eGFR <15 mL/min/1.73 mÂ²).
*   **Exogenous acids/Poisonings**: [[Effects of Alcohol|Ethanol]], methanol, ethylene glycol, [[Aspirin (Acetyl Salicylic Acid)\|salicylates]], [[iron]], [[isoniazid]], paraldehyde.

*Mnemonic for High Anion Gap Metabolic Acidosis:*
**MUDPILES**
*   **M** - Methanol
*   **U** - [[Uremia]] ([[Acute renal failure|renal failure]])
*   **D** - Diabetic ketoacidosis
*   **P** - Paraldehyde / Propylene glycol
*   **I** - Iron / Isoniazid / Inborn errors of metabolism
*   **L** - Lactic acidosis (e.g., sepsis, shock)
*   **E** - Ethylene glycol / Ethanol
*   **S** - Salicylates

#### 2. Normal Anion Gap Metabolic Acidosis (NAGMA)
Also known as **hyperchloremic metabolic acidosis**, this occurs when bicarbonate is lost directly from the body. Since no new unmeasured anion is generated, the kidneys retain chloride ions to maintain electrochemical neutrality. This reciprocal increase in chloride results in a normal anion gap.

**Causes:**
*   **Gastrointestinal bicarbonate loss**: [[Acute Diarrhoeal Diseases|Diarrhea]], ureteral sigmoidostomy, rectourethral fistula, fistulas or drainage of the small bowel or pancreas.
*   **Renal loss of bicarbonate**: Proximal renal tubular acidosis (Type 2), use of [[carbonic anhydrase inhibitors]] (e.g., [[acetazolamide]]), tubular damage from drugs or toxins.
*   **Decreased renal hydrogen ion excretion**: Distal renal tubular acidosis (Type 1), Type 4 renal tubular acidosis (aldosterone deficiency), use of [[potassium-sparing diuretics]].
*   **Increased hydrogen chloride production**: Parenteral alimentation, ammonium chloride ingestion.

---

### Special Considerations

#### Low Anion Gap and Hypoalbuminemia
*   [[Plasma Proteins|Hypoalbuminemia]] is the most common cause of a falsely low or normal anion gap.
*   Albumin represents about half of the total unmeasured anion pool. 
*   **Correction**: For every decrease of 1 g/dL of plasma albumin, the plasma anion gap decreases by 2.5 mEq/L. The calculated anion gap must be adjusted for low albumin levels to prevent masking a true high anion gap acidosis.

#### Urinary Anion Gap
The urinary anion gap is used to determine the exact etiology of a normal anion gap metabolic acidosis (differentiating renal vs. extrarenal causes).
*   **Formula**: Urinary [Naâº] + [Kâº] âˆ’ [Clâ»].
*   It serves as an indirect estimation of renal ammonium (NHâ‚„âº) excretion.
*   **Negative Urinary Anion Gap**: Indicates appropriate renal response to systemic acidosis (increased ammonium and chloride excretion). Seen in extrarenal bicarbonate losses like diarrhea.
*   **Positive Urinary Anion Gap**: Implies impaired ammonium excretion, pointing to a renal etiology such as renal tubular acidosis.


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
