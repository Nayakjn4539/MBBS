---
status: pending
tags: []
subject: Pathology
topic: Environmental And Nutritional Diseases
up: 316
---

# Arsenic

### Arsenic Toxicity and Chemical Carcinogenesis

Arsenic is a significant environmental toxin and a well-established **chemical carcinogen**. Chronic exposure to this toxic element is directly implicated in the pathogenesis of specific human malignancies.

#### Major Malignancies Associated with Arsenic Exposure

The carcinogenic effects of arsenic primarily target the integumentary and hepatobiliary systems, leading to the development of:
*   **Skin Cancer** 
*   **Hepatic Angiosarcoma** 

| Chemical Carcinogen | Associated Cancers |
| :--- | :--- |
| **Arsenic** | Skin Cancer, Hepatic Angiosarcoma |
| **Polyvinyl chloride** (PVC) | Hepatic Angiosarcoma |
| **[[Hepatocellular carcinoma\|Aflatoxin]]** | [[Hepatocellular Carcinoma]] (HCC) |
| **Benzene** | [[Leukemia]], [[Acute Myeloid Leukemia]] ([[Acute Myeloid Leukemia\|AML]]) |

#### Focus: Hepatic Angiosarcoma

[[Angiosarcoma]] of the liver is a rare, but **highly malignant** vascular tumor associated with specific toxic environmental exposures. 

*   **Established Risk Factors:** The development of this tumor is classically linked to chronic exposure to:
    *   **Arsenic** 
    *   **Polyvinyl chloride** (PVC) 
    *   **Thorotrast** 
*   **Organ Predominantly Affected:** Liver.
*   **Immunohistochemistry (IHC) Markers:** As a tumor of vascular origin, hepatic angiosarcoma tests positive for specific endothelial markers, which are critical for diagnostic confirmation:
    *   **CD31**
    *   **[[Platelets|von Willebrand factor]]** (vWF)
    *   **[[Coagulation Cascade)|Factor VIII]]**
    *   **Vascular Endothelial Growth Factor** (VEGF)

> [!warning] Diagram Alert
> Flowchart illustrating chronic arsenic exposure leading to cellular dysplasia and its progression to either skin cancer or hepatic angiosarcoma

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
