---
status: pending
tags: []
subject: Pathology
topic: Oral Cavity
up: 552
---

# Erythroplakia

**Definition and Overview**
*   Erythroplakia (also referred to as erythroplasia) indicates a red patch in the oral cavity that is difficult to clinically categorize as any other established disease entity.
*   It is a significant precancerous lesion of the oral mucosa that can serve as a background for the development of invasive [[squamous cell carcinoma]]. 

**Clinical Features and Morphology**
*   **Gross Appearance:** It classically presents as a well-defined, velvety, granular, or nodular red lesion.
*   **Surface Characteristics:** The lesion almost always presents with superficial erosions.
*   **Thickness:** Unlike its white-patch counterpart ([[leukoplakia]]), epidermal thickening is highly unusual in erythroplakia. 

**Common Anatomical Sites**
The lesions most frequently arise in specific locations within the oral cavity:
*   Soft palate
*   Floor of the mouth
*   Ventral surface of the tongue
*   Retromolar area

> [!warning] Diagram Alert
> anatomical map of the oral cavity highlighting the soft palate, floor of mouth, ventral tongue, and retromolar area showing a velvety red patch characteristic of erythroplakia

**Pathological Significance and Management**
*   **Malignant Potential:** The presence of erythroplakia is highly suggestive of underlying squamous cell dysplasia.
*   **Diagnostic Approach:** Because of its strong association with severe dysplasia and malignancy, erythroplakia must frequently be biopsied to definitively rule out underlying carcinoma.

**Mnemonic for Common Sites of Erythroplakia**
**S**ome **F**olks **V**iew **R**edness:
*   **S**oft palate
*   **F**loor of the mouth
*   **V**entral surface of the tongue
*   **R**etromolar area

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
