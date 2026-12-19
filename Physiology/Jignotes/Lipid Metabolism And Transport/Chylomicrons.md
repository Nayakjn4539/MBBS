---
status: pending
tags: []
subject: Physiology
topic: Lipid Metabolism And Transport
up: 728
---

# Chylomicrons

### Chylomicrons: Overview and Composition

Chylomicrons are large, triglyceride-rich [[lipoproteins]] responsible for the transport of dietary (exogenous) [[lipids]] from the small intestine to peripheral tissues and the liver. 

*   **Primary Function:** The delivery of dietary [[triglycerides]] (in the form of [[free fatty acids]]) to skeletal muscle and [[cardiac muscle]] for energy utilization, and to adipose tissue for storage.
*   **Composition:** They are the least dense of all circulating lipoproteins due to their massive lipid-to-protein ratio. 
    *   Contain approximately 85% triglycerides.
    *   Carry dietary free cholesterol, cholesterol esters, [[phospholipids]], and lipid-soluble vitamins.
    *   Structurally supported by specific apoproteins (such as [[Apolipoproteins|Apolipoprotein B]] and Apolipoprotein E).

> [!warning] Diagram Alert
> structural composition of a chylomicron showing the hydrophobic triglyceride and cholesterol ester core surrounded by a hydrophilic shell of phospholipids, free cholesterol, and apolipoproteins

### Synthesis and Secretion

1.  **Absorption:** Dietary [[fats]] are digested and absorbed by [[Absorption of Carbohydrates|enterocytes]] lining the small intestine.
2.  **Assembly:** Inside the enterocytes, absorbed lipids are re-esterified into triglycerides and packaged together with [[cholesterol]] and apoproteins to form nascent chylomicrons.
3.  **Lymphatic Transport:** Because of their large size, chylomicrons cannot pass directly into intestinal capillaries. Instead, they are secreted into the lymphatic system (specifically the lacteals).
4.  **Systemic Entry:** They travel through the lymphatic vessels and empty directly into the venous bloodstream via the thoracic duct. This route allows them to bypass initial extraction by the liver (first-pass metabolism).

### Metabolism and Transport Pathway

The lifecycle of chylomicrons relies heavily on enzymatic reactions that occur along the endothelial lining of the peripheral circulation.

*   **Peripheral Digestion:** As mature chylomicrons circulate through the capillary beds of adipose tissue, skeletal muscle, and cardiac muscle, they encounter the enzyme [[lipoprotein lipase]] (LPL).
*   **LPL Action:** LPL digests the triglycerides contained within the chylomicrons, liberating free fatty acids and [[glycerol]].
*   **Tissue Uptake:** 
    *   Free fatty acids are taken up by myocytes and oxidized for ATP production (energy).
    *   Free fatty acids are taken up by adipocytes to be re-esterified and stored as triglycerides.
*   **Interaction with HDL:** While circulating, chylomicrons can exchange components with [[High Density Lipoprotein\|high-density lipoprotein]] ([[High Density Lipoprotein|HDL]]), receiving additional cholesterol through the action of the cholesterol ester transport protein (CETP).
*   **Remnant Formation:** As the central triglyceride core is depleted, the chylomicron shrinks in size and undergoes transformation into a chylomicron remnant.

| Stage | Lipid Content | Primary Action / Location |
| :--- | :--- | :--- |
| **Nascent Chylomicron** | Highly concentrated triglycerides (~85%) | Secreted by the intestine into the lymphatic system. |
| **Mature Chylomicron** | Triglycerides, cholesterol, apoproteins | Travels in the bloodstream; acted upon by lipoprotein lipase in muscle and adipose tissue. |
| **Chylomicron Remnant** | Depleted of triglycerides, rich in cholesterol | Returns to the liver for clearance. |

### Hepatic Clearance of Chylomicron Remnants

*   After offloading most of their triglycerides, the resulting chylomicron remnants continue to circulate until they reach the liver.
*   The liver clears these remnants from the bloodstream via [[receptor-mediated endocytosis]].
*   This clearance process is primarily mediated by Apolipoprotein E (Apo E) located on the surface of the chylomicron remnant, which binds to Apo E-mediated receptors on the [[Bilirubin Metabolism\|hepatocytes]].
*   Inside the liver, the remaining lipids (including dietary cholesterol) are processed, stored, or repackaged into [[very low-density lipoproteins]] ([[Very low density Lipoprotein|VLDL]]) for redistribution.

> [!warning] Diagram Alert
> flowchart showing the lifecycle of chylomicrons from the intestine, transport via lymphatics, interaction with lipoprotein lipase in peripheral tissues, and clearance of chylomicron remnants by the liver

### Mnemonic
To easily remember the lifecycle and key characteristics of Chylomicrons, use **C-H-Y-L-O**:
*   **C**arries dietary fats
*   **H**eavy with triglycerides (85%)
*   **Y**ields free fatty acids via lipoprotein lipase
*   **L**ymphatic system is the initial route of entry
*   **O**ffloads remnants to the liver (mediated by Apo E)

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
