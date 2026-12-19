---
status: pending
tags: []
subject: Biochemistry
topic: Acid Base Balance
up: 627
---
# Phosphate Buffer

### [[Phosphate Buffer|Phosphate Buffer System]]

The phosphate buffer system is a crucial mechanism for maintaining acid-base balance within the body, functioning primarily as an intracellular buffer and a urinary buffer. It is composed of a mixture of a weak acid and its conjugate base, specifically acid phosphate ($H_2PO_4^-$) acting as the proton donor and basic phosphate ($HPO_4^{2-}$) acting as the proton acceptor. 

#### Chemical Components and pKa
Phosphoric acid ($H_3PO_4$) is a polyprotic acid with three distinct pKa values:
*   $H_3PO_4 \rightleftharpoons H^+ + H_2PO_4^-$ (pKa = 1.96)
*   $H_2PO_4^- \rightleftharpoons H^+ + HPO_4^{2-}$ (pKa = 6.86)
*   $HPO_4^{2-} \rightleftharpoons H^+ + PO_4^{3-}$ (pKa = 12.4)

In the human body, the relevant buffering pair is $Na_2HPO_4$ (alkaline phosphate) and $NaH_2PO_4$ (acid phosphate), which operates with a pKa of 6.86. Because this pKa is very close to the physiological pH of 7.4, the system is chemically highly effective at resisting pH changes in the range of 5.9 to 7.9. 

#### Physiological Ratio and the Henderson-Hasselbalch Equation
The proportion of basic to acidic phosphate in the [[Blood|blood plasma]] can be calculated using the Henderson-Hasselbalch equation:
*   **pH = pKa + log [salt]/[acid]**
*   $7.4 = 6.86 + log \frac{[Na_2HPO_4]}{[NaH_2PO_4]}$
*   $0.54 = log \frac{[Na_2HPO_4]}{[NaH_2PO_4]}$
*   **Antilog of 0.54 ≈ 4**

Thus, at a normal [[Acid Base Equillibrium|blood pH]] of 7.4, the ratio of alkaline phosphate to acid phosphate is **4:1**. 

#### Mechanism of Buffering Action
The phosphate buffer system responds to metabolic acid or alkali loads by converting strong acids and bases into weakly dissociating compounds, which are subsequently excreted in the urine.

*   **Buffering of Strong Acids:** When a strong acid enters the blood, it is neutralized by the alkaline component ($Na_2HPO_4$). The strong acid is converted into the weakly acidic $NaH_2PO_4$, which travels to the kidneys and is excreted, thereby increasing urine acidity.
*   **Buffering of Strong Bases:** When a strong alkali enters the blood, it is neutralized by the acidic component ($NaH_2PO_4$). This reaction yields the basic $Na_2HPO_4$ and water, and the excess basic phosphate is excreted to increase urine alkalinity.

> **Mnemonic:** **B-A-B-A**
> **B**asic phosphate **A**ccepts protons (acids). 
> **A**cidic phosphate **B**uffers **A**lkali (bases).

> [!warning] Diagram Alert
> Flowchart demonstrating the chemical reactions of the phosphate buffer system neutralizing a strong acid (HCl) and a strong base (NaOH), highlighting the corresponding end products excreted in urine.

#### Role in Renal Regulation and Titratable Acidity
The phosphate buffer system works in close conjunction with the kidneys and is the primary buffer in renal tubular fluid. 

1. **Hydrogen Ion Secretion:** As the tubular fluid passes down the renal tubules (starting in the proximal tubules and continuing to the distal tubules), $H^+$ ions are actively secreted into the lumen in exchange for $Na^+$ ions reabsorbed into the blood plasma.
2. **Buffering in the Lumen:** The basic phosphate ($Na_2HPO_4$) in the tubular fluid buffers the secreted $H^+$ ions, converting into acid phosphate ($NaH_2PO_4$).
3. **Acid Excretion:** This conversion safely lowers the pH of the tubular fluid (down to a maximum acidification limit of pH 4.5) while trapping the acid for elimination. 

This specific mechanism accounts for the majority of the titratable acidity of urine, which is a direct measure of the net acid excreted by the kidneys.

#### Clinical Advantages and Disadvantages

| Feature | Description | 
| :--- | :--- |
| **Advantage** | It is an exceptionally effective chemical buffer because its pKa (6.86) approaches physiological pH (7.4) and it possesses multiple ionizable groups. It is a highly efficient intracellular buffer and urinary buffer. |
| **Disadvantage** | Its concentration in the [[extracellular fluid]] and blood plasma is very low (approximately 1.0 mmol/L). Consequently, its total buffering capacity in the blood is vastly inferior compared to the bicarbonate buffer system. |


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
