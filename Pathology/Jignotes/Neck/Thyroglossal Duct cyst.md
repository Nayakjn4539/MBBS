---
status: pending
tags: []
subject: Pathology
topic: Neck
up: 555
---

# Thyroglossal Duct Cyst

### Embryology and Pathogenesis
A thyroglossal duct cyst is a developmental anomaly arising from the persistent remnants or vestiges of the thyroglossal duct. 
* During normal embryogenesis, the [[thyroid gland]] develops at the base of the tongue at a specific anatomical landmark called the foramen caecum.
* The developing gland then descends into the anterior neck through a tract known as the thyroglossal duct.
* Normally, the thyroglossal duct completely involutes and disappears by the 6th week of embryonic life. 
* If the duct fails to obliterate, the persistent epithelial remnants can undergo cystic dilation, resulting in the formation of a thyroglossal duct cyst.

> [!warning] Diagram Alert
> Embryological descent of the thyroid gland showing the pathway of the thyroglossal duct from the foramen caecum to the anterior neck, highlighting the locations where a cyst can form.

### Clinical Presentation and Location
* **Location:** It is the most common medial cervical cyst (midline neck cyst). 
* **Position:** It presents as an anterior neck mass that is strictly located in the midline. 
* **Level:** It is most frequently found at or just below the level of the hyoid bone, though it can rarely occur as high as the base of the tongue.
* **Distinguishing Feature:** Because it is attached to the base of the tongue and the hyoid bone via the tract, the cyst classically elevates upon swallowing or protrusion of the tongue.

### Histopathology (Microscopic Features)
The diagnosis of a thyroglossal duct cyst is confirmed by examining the cyst wall and its lining:
* **Epithelial Lining:** The cyst can be lined by stratified squamous epithelium, respiratory epithelium (pseudostratified ciliated columnar), or a mixture of both. 
* **Cyst Wall:** The underlying fibrous connective tissue wall often contains scattered elements of normal thyroid tissue (follicles) and sometimes lymphoid aggregates.

### Differential Diagnosis of Neck Cysts
Understanding whether a neck mass is midline or lateral is crucial for reaching a correct diagnosis.

| Feature | Medial cervical cysts (Midline) | Lateral cervical cysts |
| :--- | :--- | :--- |
| **Location** | Midline of the neck | Lateral side of the neck (often along the sternocleidomastoid muscle) |
| **Common Examples** | - Thyroglossal duct cyst <br> - Midline dermoid cyst | - Branchial cyst (lymphoepithelial cyst) <br> - Parathyroid cyst <br> - Cervical thymic cyst <br> - Cystic hygroma |
| **Origin** | Embryonic descent pathways | Branchial cleft remnants, lymphatic malformations |

*Mnemonic to remember the location of common neck cysts:*
**M**idline = **M**outh's descent (**M**edial -> Thyroglossal duct cyst from the tongue).
**L**ateral = **L**ymph and c**L**efts (Lymphoepithelial cyst / Branchial cyst).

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
