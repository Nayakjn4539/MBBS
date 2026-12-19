---
status: pending
tags: []
subject: Physiology
topic: Acid Base Regulation
up: 373
---

# Phosphate buffer

### [[Phosphate Buffer|Phosphate Buffer System]] in Acid-Base Regulation

The phosphate buffer system is a crucial mechanism for maintaining acid-base homeostasis, operating primarily within the [[Chemical acid-base buffer systems|intracellular fluid]] (ICF) and the renal tubules. Although its concentration in the [[extracellular fluid]] (ECF) is relatively low compared to the bicarbonate buffer system, it plays an indispensable role in the renal excretion of daily acid loads.

#### Chemical Components and Basic Reaction
The phosphate buffer system consists of a weak acid and its conjugate base:
*   **Weak Acid:** Dihydrogen phosphate ($H_2PO_4^-$)
*   **Conjugate Base:** Hydrogen phosphate ($HPO_4^{2-}$)

**Buffering Reaction:** 
$H^+ + HPO_4^{2-} \leftrightarrow H_2PO_4^-$

*   **When an acid is added:** The excess hydrogen ions ($H^+$) combine with $HPO_4^{2-}$ to form $H_2PO_4^-$, minimizing the drop in pH.
*   **When a base is added:** $H_2PO_4^-$ donates a $H^+$ to neutralize the base, forming $H_2O$ and $HPO_4^{2-}$.

#### Key Properties and Effectiveness
| Property | Characteristic | Clinical Significance |
| :--- | :--- | :--- |
| **pKa Value** | ~6.8 | Operates closest to its maximum buffering capacity in the physiological pH range, making it highly effective. |
| **Location of Action** | Principally in the intracellular fluid and renal tubular fluid. | High intracellular concentrations make it a dominant ICF buffer; concentration in tubular fluid makes it a major urinary buffer. |
| **Buffering Power in Blood** | Relatively low | Due to low overall concentration in the extracellular fluid compared to bicarbonate. |

#### Role in Renal Acid Excretion (Urinary Buffering)
The kidneys must excrete approximately 50 to 100 mEq of non-volatile metabolic acids daily. Because the minimum possible urine pH is 4.0 to 4.5, free hydrogen ions cannot be excreted in sufficient quantities. Secreted $H^+$ must be bound to urinary buffers, predominantly phosphate buffer and ammonia buffer.

**Mechanism of Renal Phosphate Buffering:**
1.  **Filtration:** Sodium hydrogen phosphate ($Na_2HPO_4$) is freely filtered at the glomerulus and enters the tubular fluid.
2.  **Secretion of $H^+$:** Renal tubular cells actively secrete $H^+$ into the tubular lumen (via $Na^+/H^+$ exchangers or $H^+$-ATPases).
3.  **Buffering:** In the lumen, the secreted $H^+$ combines with the filtered $HPO_4^{2-}$ to form $H_2PO_4^-$. 
4.  **Excretion:** The newly formed $H_2PO_4^-$ forms a sodium salt ($NaH_2PO_4$) and is safely excreted in the urine, carrying the excess acid out of the body.

> [!warning] Diagram Alert
> Flowchart demonstrating H+ secretion from the renal tubular cell, combining with filtered NaHPO4 in the lumen to form NaH2PO4 for excretion, coupled with the generation of new HCO3- inside the cell

#### Generation of "New" Bicarbonate
A critical consequence of the phosphate buffering mechanism in the kidneys is the net addition of "new" bicarbonate to the blood. 
*   Inside the renal tubular cells, $CO_2$ combines with $H_2O$ (catalyzed by carbonic anhydrase) to form $H_2CO_3$, which dissociates into $H^+$ and $HCO_3^-$.
*   When the secreted $H^+$ is buffered by $HPO_4^{2-}$ in the lumen, it is permanently removed from the body.
*   For every $H^+$ that is excreted as $NaH_2PO_4$, one **new** $HCO_3^-$ ion is generated within the tubular cell and transported across the basolateral membrane into the [[peritubular capillaries]].
*   This replenishes the alkali reserve of the body.

#### Measurement: Titratable Acidity
The acid excreted in combination with urinary buffers (primarily phosphate) is quantified clinically as titratable acidity. 
*   **Procedure:** Alkali ($OH^-$) is added to a collected urine sample to titrate its pH back to the normal plasma pH of 7.4.
*   **Significance:** The amount of alkali required corresponds exactly to the amount of $H^+$ that was buffered by the phosphate buffer system and other minor weak acids. *(Note: It does not measure the $H^+$ excreted as ammonium ($NH_4^+$) because the pKa of the ammonia system is ~9.0)*.

**Mnemonic:**
**P**hosphate is the **P**rimary **P**roton buffer for **P**roducing **T**itratable acidity. (P-P-P-P-T)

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
