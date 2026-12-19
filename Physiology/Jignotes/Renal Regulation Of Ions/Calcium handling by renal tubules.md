---
status: pending
tags: []
subject: Physiology
topic: Renal Regulation Of Ions
up: 361
---

# Calcium handling by renal tubules

### Overview of Renal Calcium Handling

The kidneys play a critical role in maintaining [[calcium homeostasis]] by tightly regulating its excretion. In the blood, [[calcium]] exists in three forms: approximately 50% as free ionized calcium (physiologically active), 40% as protein-bound calcium (mostly to [[albumin]]), and 10% as complexed calcium (bound to anions like citrate or phosphate). 

Only the free ionized calcium and complexed calcium can pass through the [[Role of capillary endothelium, basement membrane, and podocytes#Glomerular Filtration Barrier|glomerular filtration barrier]]. It is important to note that **there is no tubular secretion of calcium** in the [[nephron]]; the urinary excretion of calcium is determined exclusively by the balance between [[renal anatomy and Physiology#Glomerular Filtration|glomerular filtration]] and [[tubular reabsorption]]. 

Under normal physiological conditions, approximately 99% of the filtered calcium is reabsorbed by the renal tubules, leaving only about 1% (100-200 mg/day) to be excreted in the urine.

> [!warning] Diagram Alert
> Schematic representation of the nephron showing the percentages of filtered calcium reabsorbed at the proximal tubule, thick ascending limb, distal convoluted tubule, and collecting duct

---

### Segmental Reabsorption of Calcium

#### 1. Proximal Tubule (PT)
*   **Amount Reabsorbed:** ~70% of the filtered load.
*   **Mechanism:** Reabsorption in this segment is primarily **passive and paracellular** (between cells). 
*   **Driving Force:** It is driven by solvent drag (following water reabsorption) and the positively charged luminal potential that develops in the second half of the proximal tubule, which repels the positively charged calcium ions into the interstitial space.

#### 2. Thick Ascending Limb (TAL) of the [[Loop of Henle]]
*   **Amount Reabsorbed:** ~20% of the filtered load.
*   **Mechanism:** Reabsorption is mostly **passive and paracellular**.
*   **Driving Force:** The Na+-K+-2Cl- symporter (NKCC2) reabsorbs ions into the cell, and potassium leaks back into the lumen via apical potassium channels (ROMK). This creates a **lumen-positive transepithelial voltage** (+8 mV), which drives positively charged calcium (and [[magnesium]]) through the tight junctions via specific proteins called claudin-16 and claudin-19.

#### 3. [[Distal Convoluted Tubule]] (DCT) and Connecting Tubule
*   **Amount Reabsorbed:** ~9% of the filtered load.
*   **Mechanism:** Reabsorption here is **active and transcellular** (through the cell) and operates entirely against an electrochemical gradient.
*   **Steps:**
    1.  **Apical Entry:** Calcium enters the cell via specialized apical calcium channels known as TRPV5.
    2.  **Intracellular Transport:** Once inside, calcium binds to calbindin-D28K, a calcium-binding protein that sequesters the ion to prevent intracellular toxicity and transports it across the cytosol.
    3.  **Basolateral Exit:** Calcium is actively extruded into the blood via a basolateral Ca++-ATPase (PMCA) and a Na+/Ca++ exchanger (NCX1).
*   **Significance:** Because this segment is highly sensitive to hormonal control, it is the primary site for the **fine-tuning** of calcium excretion.

#### 4. [[Collecting Duct]] (CD)
*   **Amount Reabsorbed:** <1% of the filtered load.
*   The terminal portion of the nephron reabsorbs a very minute fraction, finalizing the urinary calcium concentration.

---

### Regulation of Calcium Reabsorption

The handling of calcium, specifically in the Thick Ascending Limb and the Distal Convoluted Tubule, is highly regulated by various hormones, acid-base states, and pharmacological agents.

| Regulatory Factor | Effect on Calcium Reabsorption | Mechanism & Target Segment |
| :--- | :--- | :--- |
| **[[Parathyroid Hormone]] (PTH)** | **Increases** | Stimulates active transcellular reabsorption in the Distal Tubule and Thick Ascending Limb. (Note: PTH actually *decreases* PT reabsorption). |
| **[[Vitamin D]] ([[1,25-Dihydroxycholecalciferol\|Calcitriol]])** | **Increases** | Increases expression of TRPV5 channels, calbindin, and basolateral extruders in the Distal Tubule. |
| **Plasma Calcium Concentration** | **Decreases** | High plasma calcium activates the calcium-sensing receptor (CaSR) in the basolateral membrane of the TAL, suppressing paracellular reabsorption. |
| **Extracellular Fluid Volume Expansion** | **Decreases** | Decreases proximal tubular sodium and water reabsorption, leading to decreased passive calcium drag. |
| **Acid-Base Status** | **Variable** | **Alkalemia** increases reabsorption (reduces excretion); **Acidemia** decreases reabsorption (increases excretion). |
| **Phosphate Loading** | **Increases** | High plasma phosphate stimulates PTH release, which subsequently drives renal calcium conservation. |

**Mnemonic to remember factors that INCREASE renal calcium reabsorption:**
**"PTH"**
*   **P** = **P**arathyroid Hormone
*   **T** = **T**hiazide diuretics (and **T**riggered by low calcium)
*   **H** = **H**ypovolemia (Volume contraction increases PT reabsorption)

---

### Applied Physiology and Pharmacological Correlates

*   **[[Loop Diuretics]] (e.g., [[Furosemide]]):** These drugs inhibit the NKCC2 transporter in the Thick Ascending Limb. This destroys the lumen-positive potential, eliminating the driving force for paracellular calcium reabsorption. Consequently, loop diuretics **increase calcium excretion** and are frequently used in the emergency management of [[hypercalcemia]].
*   **[[Thiazide Diuretics]]:** These agents act on the Distal Convoluted Tubule by inhibiting the Na+/Cl- cotransporter. This indirectly enhances basolateral Na+/Ca++ exchange, leading to **increased calcium reabsorption** (decreased excretion). Thiazides are commonly prescribed to patients with recurrent calcium-based kidney stones (nephrolithiasis) to reduce urinary calcium levels.
*   **Familial Hypomagnesemic Hypercalciuria:** A genetic condition caused by inactivating mutations in the tight junction protein claudin-16. This defect blocks the paracellular pathway in the Thick Ascending Limb, leading to massive renal wasting of calcium and magnesium, ultimately resulting in [[nephrocalcinosis]] and kidney damage.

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
