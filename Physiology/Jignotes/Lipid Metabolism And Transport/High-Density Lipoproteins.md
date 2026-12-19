---
status: pending
tags: []
subject: Physiology
topic: Lipid Metabolism And Transport
up: 732
---

# High-Density Lipoproteins

### Overview of High-Density Lipoproteins (HDL)
High-density lipoproteins (HDL) are a critical class of cholesterol-rich [[lipoproteins]] responsible for maintaining lipid homeostasis in the bloodstream and peripheral tissues. Within the context of [[Metabolic Profile of Adipose Tissue#Lipid Metabolism|lipid metabolism]], HDL serves as a major transport vehicle that actively manages the distribution and clearance of [[cholesterol]] throughout the body. 

### Key Functions of HDL
**1. Peripheral Cholesterol Clearance**
*   HDL actively removes excess cholesterol from the periphery.
*   A major source of this scavenged cholesterol comes from macrophage-engulfed dead cells in peripheral tissues. 
*   This scavenging process is essential for preventing the dangerous buildup of lipid plaques in blood vessels.

**2. Targeted Cholesterol Delivery**
HDL does not solely excrete cholesterol; it selectively delivers it to specific cellular targets that require cholesterol for physiological functions:
*   **Proliferating cells:** Delivers structural cholesterol needed for the synthesis of new [[Cell Membrane|cell membranes]].
*   **Steroidogenic cells:** Provides the crucial precursor necessary to synthesize [[steroid hormones]] (e.g., in the [[adrenal cortex]] and gonads).
*   **Bile-producing [[Bilirubin Metabolism|hepatocytes]]:** Transports cholesterol back to the liver, where it is utilized for bile acid synthesis or directly excreted into the biliary system. 

### Interactions with Other Lipoproteins
During circulation, HDL actively shares its lipid cargo with other transport particles, continuously altering their composition. 
*   **Cholesterol ester transport protein (CETP):** This vital enzyme facilitates the transfer of cholesterol from HDL to mature [[chylomicrons]] and very-low-density lipoproteins (VLDL).
*   As a direct result of CETP activity, the total cholesterol content within remnant particlesâ€”such as chylomicron remnants, [[intermediate-density lipoproteins]] (IDL), and [[low-density lipoproteins]] (LDL)â€”can significantly vary.

> [!warning] Diagram Alert
> Flowchart illustrating the pathway of HDL picking up excess cholesterol from peripheral macrophages and transferring it via CETP to VLDL/chylomicrons, or delivering it directly to the liver hepatocytes

### Clinical Significance
Because of its role in clearing cholesterol from the periphery, HDL is widely recognized for its protective cardiovascular effects. 

| Lipoprotein Type | Primary Role in Lipid Transport | Clinical Implication |
| :--- | :--- | :--- |
| **High-density lipoproteins (HDL)** | Transports excess cholesterol *away* from tissues to the liver for excretion. | Known as "good cholesterol"; higher levels reduce the risk of [[atherosclerosis]] and [[Cardiovascular Diseases\|cardiovascular disease]]. |
| **Low-density lipoproteins (LDL)** | Transports cholesterol *to* the peripheral tissues. | Known as "bad cholesterol"; small, dense particles can be highly atherogenic and promote plaque formation upon endothelial damage. |

> **Mnemonic for Lipoproteins:**
> **H**DL = **H**ealthy (Takes cholesterol away from arteries)
> **L**DL = **L**ethal (Leaves cholesterol in arteries)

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
