---
status: pending
tags: []
subject: Physiology
topic: Renal Blood Flow
up: 326
---
# Oxygen consumption in cortex and medulla
The kidneys receive approximately 25% of the total [[cardiac output]] (about 1.2–1.3 L/min in a resting adult), which is remarkably high relative to their weight. Despite this massive blood flow, the overall arteriovenous oxygen difference for the whole kidney is extremely low—only about 14 mL/L of blood (compared to 62 mL/L for the brain and 114 mL/L for the heart). 

The primary reason for this enormous renal blood flow is not to meet baseline metabolic demands, but rather to supply enough plasma for high-volume [[renal anatomy and Physiology#Glomerular Filtration|glomerular filtration]]. However, the distribution of blood flow and oxygen consumption is highly heterogeneous between the renal cortex and the renal medulla.

---

### Oxygen Consumption in the Renal Cortex
The renal cortex is the primary site of blood filtration and receives the vast majority of the renal blood supply.
*   **Blood Flow Rate:** Extremely high, approximately **5 mL/g/min**.
*   **Primary Function:** Filtration of large volumes of blood through the glomeruli.
*   **Oxygen Extraction:** Because the blood flow is vastly disproportionate to the metabolic needs of the cortical tissue, very little oxygen is extracted per unit volume of blood.
*   **Tissue Oxygen Tension ($PO_2$):** High, maintained at approximately **50 mm Hg**.

### Oxygen Consumption in the Renal Medulla
The renal medulla receives a much smaller fraction of the renal blood supply, which is physiologically necessary to prevent the “washout” of the medullary osmotic gradient required for urine concentration. 

*   **Blood Flow Rate:** Relatively low and decreases progressively deeper into the tissue. The outer medulla receives about **2.5 mL/g/min**, while the inner medulla receives only about **0.6 mL/g/min**.
*   **Primary Function:** Maintenance of the [[medullary interstitium]] hyperosmolality and intense active transport, particularly the reabsorption of $Na^+$ in the thick ascending limb of Henle.
*   **Oxygen Extraction:** The metabolic work performed in the medulla is immense. Because of the low regional blood supply, relatively large amounts of $O_2$ must be extracted from the available blood to support this intense metabolic activity.
*   **Tissue Oxygen Tension ($PO_2$):** Low, dropping to approximately **15 mm Hg**.

#### Clinical Significance of Medullary Hypoxia
Due to its combination of high metabolic demand and low baseline $PO_2$, the renal medulla operates on the brink of [[hypoxia]]. 
*   **Vulnerability to Ischemia:** If renal blood flow is further reduced (e.g., in shock or severe hypotension), the medulla is highly susceptible to ischemic damage and [[Acute kidney Injury|acute tubular necrosis]].
*   **Protective Paracrine Mechanisms:** To protect the tissue, local vasodilators such as nitric oxide (NO), [[prostaglandins]] (like $PGE_2$), and various cardiovascular peptides function in a paracrine manner to carefully maintain the delicate balance between the low blood flow and the high metabolic needs.

---
### Comparison of Renal Cortex and Medulla

| Feature | Renal Cortex | Renal Medulla |
| :--- | :--- | :--- |
| **Blood Flow Rate** | Very high (~5.0 mL/g/min) | Low (0.6 - 2.5 mL/g/min) |
| **Primary Hemodynamic Goal** | High-volume glomerular filtration | Maintain osmotic gradient |
| **Oxygen Extraction** | Low | High |
| **Tissue $PO_2$** | ~50 mm Hg | ~15 mm Hg |
| **Metabolic Workload** | Moderate (relative to flow) | Extremely high (active $Na^+$ reabsorption) |
| **Vulnerability to Ischemia**| Low to moderate | Very high (prone to hypoxic injury) |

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
