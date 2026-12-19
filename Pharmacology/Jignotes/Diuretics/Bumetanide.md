---
status: pending
tags: []
subject: Pharmacology
topic: Diuretics
up: 639
---

# Bumetanide

### Classification
**Bumetanide** is a highly potent, fast-acting synthetic agent belonging to the class of **[[loop diuretics]]** (also known as **high-ceiling diuretics**). It is notably the most potent drug within its class. 

---

### Mechanism of Action
* **Target Site:** Bumetanide acts primarily on the **thick ascending limb** of the **[[loop of Henle]]** within the **[[nephron]]**.
* **Molecular Target:** It reversibly binds to and inhibits the **Na+-K+-2Cl- cotransporter** (NKCC2) on the luminal membrane.
* **Physiological Effect:** 
  * By blocking this transporter, it profoundly decreases the tubular reabsorption of **[[sodium]]**, **[[potassium]]**, and **chloride**.
  * The disruption of this transporter also abolishes the lumen-positive transepithelial potential difference, which normally drives the paracellular reabsorption of divalent cations. This leads to a marked increase in the excretion of **[[calcium]]** and **[[magnesium]]**.
  * The increased sodium load delivered to the **[[distal convoluted tubule]]** and **[[collecting duct]]** stimulates compensatory potassium and hydrogen ion secretion, frequently resulting in **[[hypokalemia]]** and **[[metabolic alkalosis]]**.

> [!warning] Diagram Alert
> Mechanism of action of loop diuretics at the thick ascending limb of the loop of Henle showing the Na+-K+-2Cl- cotransporter

---

### Pharmacokinetics
* **Absorption:** It is rapidly and almost completely absorbed after oral administration. It is significantly **better absorbed** and more highly bioavailable than **[[furosemide]]**.
* **Potency:** It is approximately 40 times more potent than **furosemide**.
* **Onset of Action:** Rapid onset, especially when given via the **intravenous route**.
* **Elimination:** Excreted primarily by the **kidneys** through both **[[renal anatomy and Physiology#Glomerular Filtration|glomerular filtration]]** and **proximal tubular secretion**. 

---

### Clinical Indications
**Bumetanide** produces a brisk and profound diuresis, making it invaluable in conditions characterized by severe fluid overload or edematous states:
1. **Acute pulmonary edema**: Provides rapid relief of pulmonary congestion and dyspnea by both profound diuresis and a direct venodilatory effect (reducing **cardiac preload**).
2. **Congestive heart failure** (CHF): Used to mobilize excess extracellular fluid and manage peripheral edema in patients unresponsive to weaker diuretics or those with advanced failure.
3. **Cirrhotic ascites** / **Hepatic cirrhosis**: Helps in the management of fluid retention, often used in conjunction with a **potassium-sparing diuretic** like **spironolactone**.
4. **[[Chronic renal failure]]**: It remains effective even at low **glomerular filtration rate** (GFR < 40 mL/min), unlike **[[thiazide diuretics]]**.
5. **Acute hypercalcemia**: Because it strongly promotes the renal excretion of calcium, it can be used alongside heavy hydration to treat dangerous elevations in serum calcium.

---

### Adverse Effects
Since **bumetanide** is a powerful diuretic, its adverse effects are primarily related to severe fluid and electrolyte imbalances.

| Electrolyte / Metabolic Parameter | Effect of Bumetanide | Associated Clinical Consequence |
| :--- | :--- | :--- |
| **Potassium** | Decreased | **Hypokalemia** (risk of **[[cardiac arrhythmias]]**) |
| **Sodium** | Decreased | **[[Hyponatremia]]**, **[[Postural Hypotension\|hypotension]]** |
| **Calcium** | Decreased | **[[Hypocalcemia]]** |
| **Magnesium** | Decreased | **[[Hypomagnesemia]]** |
| **Hydrogen ions** | Decreased | **Metabolic alkalosis** |
| **[[Uric Acid Synthesis Inhibitors\|Uric acid]]** | Increased | **[[Gout and Hyperuricemia\|Hyperuricemia]]** (may precipitate **gout**) |

**Other Important Adverse Effects:**
* **[[Ototoxicity]]**: May cause dose-dependent hearing loss, tinnitus, or vertigo. This risk is lower with bumetanide than with **ethacrynic acid**, but it can occur, particularly with rapid intravenous administration or when combined with other ototoxic agents.
* **[[Metabolic Acidosis|Dehydration]]** and **Hypovolemia**: Excessive diuresis can lead to circulatory collapse and poor organ perfusion.

> **Mnemonic for Loop Diuretic Adverse Effects:**
> **OH DANG!**
> **O**totoxicity
> **H**ypokalemia
> **D**ehydration
> **A**lkalosis (metabolic)
> **N**ephritis (interstitial)
> **G**out (due to hyperuricemia)

---

### Drug Interactions
* **[[Aminoglycosides]]**: Co-administration dramatically increases the risk of irreversible **ototoxicity** and **nephrotoxicity**.
* **Nonsteroidal anti-inflammatory drugs** (NSAIDs): NSAIDs inhibit the synthesis of renal prostaglandins (which normally mediate some of the diuretic and venodilatory effects of loop diuretics). This blunts the diuretic efficacy of **bumetanide**.
* **Cardiac glycosides** (e.g., **[[Digoxin]]**): Diuretic-induced **hypokalemia** severely increases the risk of **digoxin toxicity** and potentially fatal **[[Common pre-operarive problems and management#Arrhythmias|arrhythmias]]**.
* **[[Lithium]]**: Reduced renal clearance of lithium can lead to **lithium toxicity**.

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
