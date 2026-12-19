---
status: pending
tags: []
subject: Pathology
topic: Kidney
up: 699
---

# Acute Tubular Injury

### Definition
[[Acute kidney Injury|Acute tubular necrosis]] (ATN), also known as acute tubular injury, is the most common and important cause of [[acute renal failure]] (ARF) or acute kidney injury (AKI). It is a clinicopathologic entity characterized by the sudden cessation of [[Renal Function Tests|renal function]] resulting from the destruction of tubular epithelial cells.

### Etiology and Classification
Based on the underlying etiology and morphology, ATN is distinguished into two primary forms:
1. **Ischaemic acute tubular necrosis**: Results from severe hypoxia and inadequate blood flow to the kidneys. It is frequently seen as a major complication of prolonged [[shock]] (e.g., hypovolemic, cardiogenic, or septic shock) or severe trauma.
2. **Toxic acute tubular necrosis**: Induced by toxic agents that directly injure the tubular epithelium. This includes endogenous toxins (e.g., [[hemoglobin]], [[myoglobin]]) and exogenous toxins (e.g., heavy metals, nephrotoxic drugs).

### Pathogenesis
Both ischemic and toxic forms share a common pathogenetic pathway that culminates in reduced glomerular filtration rate (GFR):
*   Severe ischemia or direct toxicity causes focal necrosis and sloughing of tubular epithelial cells.
*   The desquamated cells, necrotic debris, and proteins precipitate in the tubular lumen to form pigmented casts.
*   These casts cause physical obstruction of the renal tubules, leading to a dramatic increase in intratubular pressure.
*   The elevated pressure directly opposes normal filtration, causing a sharp drop in glomerular filtration rate.
*   Simultaneously, the damage to the tubular lining allows for the "back-leakage" of tubular fluid into the renal interstitium, which further exacerbates oliguria and renal failure.

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of Acute Tubular Necrosis showing the progression from tubular injury/necrosis to cast formation, tubular obstruction, fluid back-leakage, and the ultimate decline in GFR

### Morphologic Features

**Gross Examination**
*   The kidney is typically enlarged, swollen, and congested.
*   The renal cortex may appear pale.
*   The cut section reveals characteristic blood pooling in the outer region of the renal medulla.

**Microscopic Examination (Light Microscopy)**
*   **Tubules**: Show prominent dilation of the proximal tubules alongside focal necrosis of the tubular epithelial cells.
*   **Casts**: The tubular lumina frequently contain characteristic pigmented casts. These are formed due to the leakage and precipitation of hemoglobin or myoglobin admixed with cellular debris.
*   **Interstitium**: Exhibits generalized edema and an infiltrate of mononuclear cells within the interstitial spaces and around the injured tubules.

### Clinical Course
The clinical syndrome accompanying ATN classically progresses through three sequential phases:

1. **Oliguric phase**: Characterized by a sudden, severe drop in urine output and a rapid rise in blood urea and creatinine (intra-renal azotemia).
2. **Diuretic phase**: Urine volume begins to increase as the glomerular filtration rate recovers, but tubular reabsorption mechanisms remain severely impaired.
3. **Phase of recovery**: Gradual restoration of normal renal function and tubular concentrating ability.

*Mnemonic to remember the phases of ATN:* **O-D-R** (**O**liguric, **D**iuretic, **R**ecovery). 

### Laboratory Findings
*   **Urine Microscopy**: The absolute hallmark diagnostic finding on urine analysis is the presence of **muddy-brown granular casts**.
*   **Blood Chemistry**: Elevated blood urea nitrogen (BUN) and serum creatinine levels consistent with acute renal failure.

### Summary Comparison of ATN Types

| Feature | Ischaemic ATN | Toxic ATN |
| :--- | :--- | :--- |
| **Primary Mechanism** | Decreased renal blood flow leading to hypoxic injury | Direct toxic damage to the tubular epithelial cells |
| **Common Causes** | Shock, severe hemorrhage, trauma, severe dehydration | Drugs, heavy metals, myoglobin (rhabdomyolysis), hemoglobin |
| **Cast Formation** | Present | Present |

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
