---
status: pending
tags: []
subject: Pathology
topic: Endocrine System
up: 875
---

# Thyroglossal Duct Cysts

### Thyroglossal Duct Cyst

**Overview**
A thyroglossal duct cyst is a benign developmental anomaly resulting from the cystic dilation of a thyroglossal duct remnant. It is a frequent cause of a congenital anterior neck mass and typically presents as a midline cervical cyst.

**Embryology and Pathogenesis**
To fully grasp the pathophysiology of a thyroglossal duct cyst, it is crucial to review the normal embryological descent of the [[thyroid gland]]:
*   **Origin:** The thyroid gland initially develops at the base of the tongue.
*   **Descent:** It then migrates downwards to its final anatomical destination in the anterior neck by traveling along an embryologic tract known as the thyroglossal duct.
*   **Involution:** Under normal physiological conditions, the thyroglossal duct completely involutes and disappears by the 6th week of embryonic life.
*   **Anatomical Landmarks:** In normal adults, the proximal end of this obliterated duct is represented by the foramen caecum located at the base of the tongue, while the distal end is represented by the pyramidal lobe of the thyroid gland.
*   **Cyst Formation:** If the thyroglossal duct fails to involute completely, the persistent epithelial remnants can undergo fluid accumulation and cystic dilation, leading to the formation of a thyroglossal duct cyst anywhere along this tract. 

> [!warning] Diagram Alert
> embryological descent of the thyroid gland from the base of the tongue to the anterior neck highlighting the path of the thyroglossal duct and potential cyst locations

**Clinical Features**
*   **Location:** It classically presents as a painless, palpable anterior neck mass. 
*   **Midline Position:** Unlike lateral neck masses (such as a lateral cervical cyst or branchial cleft cyst), a thyroglossal duct cyst is characteristically located in the midline of the neck.
*   **Physical Examination:** Because the cyst is embryologically tethered to the base of the tongue and the hyoid bone, it typically moves upward when the patient swallows or protrudes their tongue. 

**Summary Table: Anatomical Boundaries of the Thyroglossal Tract**

| Anatomical Marker | Representation in Adult Anatomy |
| :--- | :--- |
| **Proximal Origin** | Foramen caecum (base of the tongue) |
| **Distal Terminus** | Pyramidal lobe (of the thyroid gland) |
| **Path of Tract** | Midline anterior neck |

*Mnemonic*
To easily remember the location and embryology of a **TDC** (thyroglossal duct cyst):
**T**ravels
**D**own
**C**enter
*(Reminds you that the thyroid gland travels down the center/midline of the neck, and its remnants form midline cysts!)*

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
