---
status: pending
tags: []
subject: Pharmacology
topic: Diuretics
up: 649
---

# Indapamide

Indapamide is a widely used thiazide-like diuretic primarily indicated for the management of [[Systemic hypertension|hypertension]] and various edematous conditions. While structurally slightly different from classic [[thiazide diuretics]] (like [[hydrochlorothiazide]]), it shares the exact same primary mechanism of action and pharmacological profile. 

> [!warning] Diagram Alert
> A structural and functional diagram of the nephron highlighting the early distal convoluted tubule (DCT) and the Na+-Cl- symporter, illustrating the exact blockade site of thiazide-like diuretics

#### Mechanism of Action
*   **Target Site:** Acts on the luminal membrane of the early distal convoluted tubule (DCT) of the [[nephron]].
*   **Action:** It competitively inhibits the Na+-Cl- symporter (cotransporter).
*   **Effect:** By blocking this transporter, it prevents the reabsorption of [[sodium]] and chloride, leading to increased urinary excretion of these ions along with water (diuresis). 

#### Pharmacokinetics
A unique and highly clinically relevant pharmacokinetic feature of indapamide compared to most other thiazide diuretics is its route of elimination:
*   **Excretion:** It primarily undergoes **hepatic excretion**. 
*   Because it relies on the liver for clearance rather than the kidneys, it can be safer or uniquely useful in certain patient profiles compared to purely renally excreted diuretics. 

#### Therapeutic Uses
Indapamide is utilized in several cardiovascular and renal conditions:
*   **Hypertension (HTN):** Serves as a first-line or add-on antihypertensive agent. 
*   **[[Edema]]:** Used to mobilize excess fluid associated with:
    *   [[Heart failure]] (HF)
    *   Liver cirrhosis
    *   [[Chronic kidney disease]] (CKD)
    *  [[General Medicine/Jignotes/Renal/Nephrotic Syndrome]]]
*   **[[Nephrogenic diabetes insipidus]]:** Paradoxically reduces urine output in these patients.
*   **Kidney stones:** Specifically used for the prevention of recurrent calcium crystals and calcium stones due to the unique ability of thiazide-class drugs to decrease urinary calcium excretion (hypocalciuria).

#### Adverse Effects
The adverse effect profile of indapamide mirrors that of the general thiazide diuretics class. It causes various metabolic and electrolyte imbalances.

**Mnemonic to remember Thiazide-like Diuretic Metabolic Side Effects:**
Think **"hyperGLUC"** and **"hypo-NaK"**
*   **hyperG** = HyperGlycemia (decreased glucose tolerance)
*   **hyperL** = [[HyperLipidemia]] (increased LDL/cholesterol)
*   **hyperU** = HyperUricemia (can precipitate gout attacks)
*   **hyperC** = [[HyperCalcemia]] (increased calcium retention)
*   **hypo-Na** = [[Hyponatremia]] (excess sodium loss)
*   **hypo-K** = [[Hypokalemia]] (excess potassium loss into urine, often leading to [[metabolic alkalosis]])

#### Summary Table: Clinical Profile of Indapamide

| Feature | Description |
| :--- | :--- |
| **Drug Class** | Thiazide-like diuretic |
| **Primary Site of Action** | Early distal convoluted tubule |
| **Molecular Target** | Na+-Cl- symporter |
| **Key Indications** | Hypertension, edema, calcium kidney stones, nephrogenic diabetes insipidus |
| **Major Excretion Pathway** | Hepatic excretion |
| **Electrolyte Disturbances** | â†“ K+, â†“ Na+, â†‘ Ca2+, â†‘ Uric Acid, â†‘ Glucose |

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
