---
status: pending
tags: []
subject: Physiology
topic: Miscellaneous
up: 1541
---

# Ivy method

### Bleeding Time (BT) Assessment
*   **Definition:** A standardized clinical laboratory test utilized to evaluate the body's ability to form a temporary hemostatic plug following vascular injury.
*   **Clinical Utility:** It primarily assesses platelet number and overall platelet functions in vivo. 

### The Ivy Method
*   **Normal Reference Range:** **5 to 11 minutes**.
*   **Core Purpose:** Used specifically for the assessment of defects in the temporary hemostatic plug.

> [!warning] Diagram Alert
> flowchart showing the procedural steps and standard application of the ivy method versus the duke method

#### Comparison of Primary Bleeding Time Methods

| Assessment Method | Normal Duration | Diagnostic Target |
| :--- | :--- | :--- |
| **Ivy Method** | 5 to 11 minutes | Evaluates platelet number and platelet functions |
| **[[Duke Method]]** | 1 to 5 minutes | Evaluates platelet number and platelet functions |

### Associated Hemostasis Investigations
The Ivy method and Duke method are part of a broader diagnostic category focusing on the **Assessment of Defects in Temporary Hemostatic Plug**. Other critical investigations in this specific evaluation panel include:
1.  **Capillary fragility test**: Measures the ability of capillaries to withstand increased stress.
2.  **Platelet aggregation test**
3.  **Platelet adhesiveness test**: Assesses platelet retention and the ability to adhere to non-endothelial surfaces.

*Mnemonic:*
To easily remember the reference ranges for the two BT methods:
*   **D**uke is **D**own (shorter time duration: **1 to 5 minutes**)
*   **I**vy reaches **H**igh (longer time duration: **5 to 11 minutes**)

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
