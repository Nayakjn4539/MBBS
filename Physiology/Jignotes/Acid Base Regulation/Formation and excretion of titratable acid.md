---
status: pending
tags: []
subject: Physiology
topic: Acid Base Regulation
up: 378
---

### Formation and Excretion of Titratable Acid

The concept of titratable acid refers to the portion of the daily non-volatile acid load that is excreted in the urine, bound to filtered buffers (primarily the [[phosphate buffer]] system). It derives its name from the laboratory method used to quantify it: measuring the amount of strong alkali (NaOH) required to titrate the urine pH back to the normal [[Acid Base Equillibrium|blood pH]] of 7.4. 

#### Physiological Significance of Urinary Buffers
The kidneys must excrete approximately 50 to 100 mEq of non-volatile acid daily to maintain acid-base homeostasis. 
*   The lowest achievable urine pH is approximately 4.0 to 4.5. 
*   At a pH of 4.5, the concentration of free [[Chemical acid-base buffer systems|hydrogen ions]] is merely 0.03 mEq/L. 
*   Without buffers, excreting 80 mEq of daily acid would require excreting over 2600 liters of urine per day. 
*   To bypass this, secreted hydrogen ions are bound to urinary buffers, allowing massive amounts of acid to be excreted without breaching the minimum pH threshold.

#### Principal Urinary Buffers for Titratable Acid
While ammonium (NH4+) is a major vehicle for acid excretion, it is *not* considered a titratable acid because its high pK (9.0) means it does not release its proton when urine is titrated back to a pH of 7.4.

| Buffer System | Role in Titratable Acid | pKa |
| :--- | :--- | :--- |
| **Phosphate buffer** | The primary buffer. Excreted as NaH2PO4. Accounts for the vast majority of titratable acidity. | 6.8 |
| **[[Kidney function tests\|Creatinine]]** | A secondary buffer, filtered at the glomerulus. | 4.9 |
| **[[Uric Acid Synthesis Inhibitors\|Uric acid]] / Urate** | A minor buffer, contributes slightly at lower urine pH. | 5.8 |

> **Mnemonic:** 
> Buffers making up Titratable Acid: **P-U-C** 
> **P**hosphate, **U**rate, **C**reatinine.

#### Cellular Mechanism of Titratable Acid Formation
The formation of titratable acid happens throughout the [[nephron]], but prominently involves the type A intercalated cells in the [[distal convoluted tubule]] and [[collecting duct]], as well as the proximal tubule. 

1. **Intracellular Generation of H+ and HCO3-:** Within the tubular epithelial cells, the enzyme carbonic anhydrase (CA-II) catalyzes the hydration of intracellular CO2 to form H2CO3, which instantly dissociates into H+ and HCO3-.
2. **Secretion of H+:** The free H+ is secreted into the tubular lumen via the apical H+-ATPase pump or the Na+-H+ antiporter. 
3. **Buffering in the Lumen:** Once in the lumen, the H+ encounters filtered basic phosphate (HPO4^2-, commonly paired with Na+ as Na2HPO4). The H+ binds to HPO4^2- to form H2PO4- (excreted as NaH2PO4). 
4. **Generation of "New" Bicarbonate:** For every H+ secreted and buffered by [[phosphate]], one "new" bicarbonate molecule is generated intracellularly and transported across the basolateral membrane into the [[peritubular capillaries]]. 
5. **Net Result:** The net process achieves the elimination of one H+ from the body and the addition of one completely new bicarbonate ion to the [[extracellular fluid]], replenishing the buffer stores depleted by daily metabolic acid production.

> [!warning] Diagram Alert
> cellular mechanism of titratable acid formation showing intracellular hydration of CO2 by carbonic anhydrase, H+ secretion into the tubular lumen, combination with phosphate buffer, and basolateral transport of new bicarbonate into the blood

#### Measurement and Clinical Calculation
In the clinical laboratory, titratable acid is quantified by measuring the amount of sodium hydroxide (NaOH) that must be added to a 24-hour urine collection to bring the urine pH back to exactly 7.4. 

*   **Net Acid Excretion (NAE):** The total amount of acid eliminated by the kidneys is calculated to assess renal response to acid-base disorders. 
*   **Formula:** `NAE = Titratable Acid + Ammonium (NH4+) - Urinary Bicarbonate (HCO3-)`. 

#### Factors Influencing Titratable Acid Excretion
*   **Filtered Load of Phosphate:** Since phosphate buffer is the main substrate, titratable acid excretion is largely limited by the amount of inorganic phosphate filtered by the glomerulus and not reabsorbed.
*   **Acidosis:** In states of [[metabolic acidosis]], the kidneys ramp up H+ secretion, increasing the conversion of HPO4^2- to H2PO4-, maximizing titratable acid excretion. However, once all filtered phosphate is titrated, any further acid excretion must rely on the synthesis and excretion of ammonium.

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
