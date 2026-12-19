---
status: pending
tags: []
subject: Physiology
topic: Diuretics
up: 388
---
### Carbonic Anhydrase Inhibitors

**Overview**
Carbonic anhydrase inhibitors (CAIs) are a class of diuretics that primarily act on the kidneys to promote the excretion of [[sodium]], bicarbonate, and water. Pharmacologically, these drugs are primarily sulfonamide derivatives.

> [!warning] Diagram Alert
> Flowchart illustrating the cellular mechanism of carbonic anhydrase inhibitors in the proximal tubule, showing the blockage of H2CO3 formation, decreased H+ secretion, and the subsequent prevention of Na+ and HCO3- reabsorption

### Mechanism of Action
*   **Primary Site of Action:** The proximal tubule of the [[nephron]], which is the segment where the enzyme carbonic anhydrase is most abundantly expressed.
*   **Secondary Site of Action:** [[Intercalated cells]] of the collecting tubule also express some carbonic anhydrase and are affected.
*   **Normal Physiology:** Under normal conditions, carbonic anhydrase catalyzes the hydration of $CO_2$ and $H_2O$ to form carbonic acid ($H_2CO_3$). This acid rapidly dissociates into $H^+$ and $HCO_3^-$. The generated $H^+$ is secreted into the tubular lumen (via $Na^+$/$H^+$ exchange) to drive the reabsorption of filtered sodium and bicarbonate.
*   **Enzyme Inhibition:** By inhibiting carbonic anhydrase, CAIs severely depress the intracellular production and secretion of acid ($H^+$) by the proximal tubules.
*   **Net Diuretic Effect:** Without $H^+$ secretion to exchange for $Na^+$, the nephron fails to reabsorb filtered bicarbonate and sodium. The retained electrolytes remain in the tubular fluid and act osmotically to hold water, leading to increased urine output (diuresis). 

### Common Examples
| Drug Class | Example | Clinical Note |
| :--- | :--- | :--- |
| Sulfonamide derivatives | **[[Acetazolamide]]** | The prototype drug of this class, widely used for its direct inhibitory effects on renal carbonic anhydrase. |

### Clinical Indications
While their overall diuretic efficacy is often weaker and more transient than loop or thiazide diuretics, CAIs are utilized to manage specific conditions associated with expanded [[Normal maintenance fluid and electrolyte requirements|extracellular fluid volume]]:
*   **[[Edema]]:** Helps to mobilize excess fluid in various edematous states.
*   **[[Cardiovascular Diseases|Hypertension]]:** Assists in lowering [[blood pressure]] by reducing extracellular fluid volume and promoting sodium loss.

*Note: The diuretic effect of most CAIs subsides within a few days of use due to the activation of renal compensatory mechanisms (such as increased renin secretion and angiotensin II formation) initiated by the decreased extracellular fluid volume.*

### Mnemonic
**"CAB"** to remember the essentials of Carbonic Anhydrase Inhibitors:
*   **C** - **C**arbonic anhydrase is the target enzyme.
*   **A** - **A**cetazolamide is the prototype drug.
*   **B** - **B**anish **B**icarbonate (forces bicarbonate loss into the urine, which can lead to mild metabolic acidosis).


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
