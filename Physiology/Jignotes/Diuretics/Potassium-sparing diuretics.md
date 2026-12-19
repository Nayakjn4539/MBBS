---
status: pending
tags: []
subject: Physiology
topic: Diuretics
up: 389
---

# Potassium-sparing diuretics

### General Overview
Potassium-sparing diuretics are a class of diuretic drugs that promote the excretion of sodium (Na+) and water while preventing the loss of potassium (K+) in the urine. They primarily exert their effects on the [[collecting duct]] and the late distal tubule of the [[nephron]].

### Mechanism of Action
To understand how these drugs work, it is important to first understand the normal physiology of the [[principal cells]] located in the collecting duct.

*   **Normal Physiology:** The hormone [[aldosterone]] binds to the intracellular mineralocorticoid receptor, leading to the upregulation and insertion of epithelial sodium channels (ENaC) on the apical (luminal) membrane and the [[Na+-K+ ATPase]] pump on the basolateral membrane. 
*   **Electrochemical Gradient:** The reabsorption of positively charged Na+ from the tubular fluid into the cell leaves a negative charge in the tubular lumen. This lumen-negative potential provides the driving electrical force for the secretion of K+ (and H+) into the tubular fluid to be excreted.
*   **Diuretic Action:** Potassium-sparing diuretics disrupt this pathway. By inhibiting Na+ reabsorption, they decrease the magnitude of the negative charge in the lumen. 
*   **Net Effect:** The diminished electrical gradient reduces the driving force for K+ secretion into the tubular fluid, thereby "sparing" potassium (decreasing K+ excretion in the urine). The reduction in luminal negative charge also facilitates Cl- reabsorption via the paracellular pathway.

> [!warning] Diagram Alert
> mechanism of action of potassium sparing diuretics in the principal cell of the collecting duct showing ENaC channels and Na-K ATPase pump

### Classification and Specific Drugs
These diuretics are divided into two main categories based on their specific target in the principal cells:

1.  **Aldosterone antagonists** (e.g., *Spironolactone*)
    *   Act by competitively antagonizing the mineralocorticoid receptor on the basolateral membrane.
    *   Prevent the aldosterone-mediated synthesis and upregulation of both ENaC and the Na+-K+ ATPase pump.
2.  **ENaC inhibitors** (e.g., *Amiloride*)
    *   Directly block the epithelial sodium channels (ENaC) on the luminal membrane, independent of the presence of aldosterone.

| Drug Class | Example | Target Site | Mechanism of Action |
| :--- | :--- | :--- | :--- |
| **Aldosterone antagonists** | *Spironolactone* | Mineralocorticoid receptor | Competitively blocks aldosterone, preventing upregulation of ENaC and Na+-K+ ATPase |
| **ENaC inhibitors** | *Amiloride* | Epithelial sodium channels | Directly blocks luminal ENaC to halt Na+ reabsorption |

### Clinical Indications
*   **Treatment and Prevention of [[Hypokalemia]]:** Often prescribed alongside [[loop diuretics]] or [[thiazide diuretics]] to counteract their potassium-wasting effects.
*   **Conditions with Increased K+ excretion:** Used in patients experiencing inappropriate or excessive potassium loss in the urine.
*   **States of [[Primary Hyperaldosteronism|Hyperaldosteronism]]:** *Spironolactone* is especially useful in conditions characterized by elevated aldosterone levels, such as [[heart failure]], hepatic cirrhosis, or conditions causing volume depletion that trigger secondary hyperaldosteronism.

### Adverse Effects
*   **[[Hyperkalemia]]:** Because these drugs actively retain potassium, their primary clinical risk is elevating plasma K+ to dangerous levels. This risk is strongly amplified if given with other medications that retain potassium (such as [[ACE Inhibitors|angiotensin-converting enzyme inhibitors]]) or in patients with preexisting [[Acute renal failure|renal failure]].

### Mnemonic
To easily remember the main drugs in this category and their function:
**A**lways **S**pare **P**otassium!
*   **A** = **Amiloride**
*   **S** = **Spironolactone**
*   **P** = **Potassium-sparing diuretics**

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
