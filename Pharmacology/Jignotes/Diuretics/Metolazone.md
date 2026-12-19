---
status: pending
tags: []
subject: Pharmacology
topic: Diuretics
up: 647
---

# Metolazone

### Overview
**Metolazone** is a thiazide-like diuretic primarily used in the management of [[edema]] and [[Systemic hypertension|hypertension]]. Although it is chemically distinct from standard [[thiazide diuretics]], it shares a similar mechanism of action but possesses unique pharmacological properties that make it particularly useful in specific clinical scenarios, such as in patients with renal impairment.

### Mechanism of Action
*   **Target Location:** It acts primarily on the [[distal convoluted tubule]] (DCT) of the [[nephron]].
*   **Molecular Target:** It binds to and inhibits the Na+-Cl- symporter at the luminal membrane.
*   **Physiological Result:** By blocking the symporter, it prevents the reabsorption of [[sodium]] and chloride ions, leading to an increased excretion of sodium, chloride, and water. This ultimately results in diuresis and a reduction in [[Normal maintenance fluid and electrolyte requirements|extracellular fluid volume]].

### Clinical Indications
**1. Edematous States**
*   **Congestive Heart Failure (CHF):** Used to relieve fluid overload, [[Hemodynamic Pulmonary Edema|pulmonary edema]], and peripheral edema.
*   **Hepatic Cirrhosis:** Helps manage [[ascites]] and fluid retention.
*   **Renal Disease:** Effective in managing edema associated with [[General Medicine/Jignotes/Renal/Nephrotic Syndrome]] and [[chronic kidney disease]]. 
*   *Clinical Pearl:* Unlike most thiazide diuretics, which lose their diuretic efficacy when the glomerular filtration rate (GFR) falls below 30-40 mL/min, **metolazone remains effective even at a low GFR (< 40 mL/min)**.

**2. Combination Therapy (Sequential Nephron Blockade)**
*   **Refractory Edema:** In patients who become resistant to [[loop diuretics]] (like [[furosemide]]), metolazone is frequently added as an adjunct therapy. 
*   **Synergistic Effect:** Blocking sodium reabsorption at multiple sites in the nephron (the thick ascending limb with a loop diuretic and the DCT with metolazone) produces a profound diuresis and overcomes diuretic resistance or "diuretic braking".

**3. Hypertension**
*   Employed for the management of essential hypertension and severe hypertension, often in combination with other antihypertensive drugs.

**4. Other Uses**
*   **Calcium Nephrolithiasis:** By promoting calcium reabsorption in the DCT, it decreases urinary calcium excretion, thereby reducing the formation of calcium oxalate stones.
*   **[[Nephrogenic Diabetes Insipidus]]:** Paradoxically helps reduce urine volume in this condition.

### Adverse Effects
Since metolazone acts similarly to thiazides, its adverse effect profile is highly comparable:
*   **Electrolyte Imbalances:**
    *   **[[Hypokalemia]]:** Increased sodium delivery to the collecting duct leads to enhanced potassium excretion.
    *   **[[Hyponatremia]]:** Due to sodium loss and impaired diluting capacity of the kidney.
    *   **Hypochloremic metabolic alkalosis:** Associated with concurrent potassium and chloride loss.
    *   **[[Hypercalcemia]]:** Due to increased calcium reabsorption in the DCT.
*   **Metabolic Disturbances:**
    *   **[[Diabetes Mellitus|Hyperglycemia]]:** May impair glucose tolerance and reduce insulin secretion.
    *   **[[Gout and Hyperuricemia|Hyperuricemia]]:** Decreases uric acid excretion, which can precipitate attacks of gout.
    *   **[[Hyperlipidemia]]:** Can cause an increase in serum cholesterol and triglyceride levels.
*   **Hypersensitivity:** As a sulfonamide derivative, cross-reactivity may occur in patients with a sulfonamide allergy.

### Comparison Table: Metolazone vs. Loop Diuretics

| Feature | Metolazone (Thiazide-like) | Loop Diuretics (e.g., Furosemide) |
| :--- | :--- | :--- |
| **Site of Action** | Distal convoluted tubule | Thick ascending limb of [[Loop of Henle]] |
| **Target Transporter** | Na+-Cl- symporter | Na+-K+-2Cl- cotransporter |
| **Diuretic Efficacy** | Moderate | High (High-ceiling diuretics) |
| **Effect on Calcium** | Decreases excretion (Can cause Hypercalcemia) | Increases excretion (Can cause [[Hypocalcemia]]) |
| **Efficacy in Low GFR** | **Remains effective (< 40 mL/min)** | Effectiveness typically decreases |
| **Role in Combination** | Add-on therapy to augment diuresis | Primary agent for rapid fluid removal |

> [!warning] Diagram Alert
> Flowchart demonstrating the concept of sequential nephron blockade using a combination of loop diuretics and metolazone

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
