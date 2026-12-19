---
status: pending
tags: []
subject: Anatomy
topic: Thoracic Blood Supply
up: 484
---

# Intercostal Arteries

### General Overview of the Intercostal Spaces
There are 11 posterior intercostal spaces and only 9 anterior intercostal spaces because only the first 10 [[ribs]] reach the anterior aspect of the body. 

> [!warning] Diagram Alert
> cross section of an intercostal space showing the costal groove and neurovascular bundle arrangement

The neurovascular bundle is located in the upper part of the intercostal space, specifically within the costal groove along the inferior border of the upper rib. This bundle travels between the internal intercostal muscle and the innermost intercostal muscle (intercostalis intimi). 

### Posterior Intercostal Arteries
These arteries are present in all 11 intercostal spaces and supply the posterior two-thirds of the [[thoracic wall]]. 

*   **Origin**:
    *   **1st and 2nd spaces**: Arise from the superior intercostal artery, which is a branch of the [[costocervical trunk]] derived from the second part of the subclavian artery.
    *   **3rd to 11th spaces**: Arise directly from the posterior aspect of the descending thoracic aorta.
*   **Course and Relations**:
    *   Because the descending thoracic aorta deviates to the left, the right posterior intercostal arteries are longer than their left counterparts. 
    *   The right arteries cross the vertebral bodies posterior to the esophagus, [[thoracic duct]], [[azygos vein]], and the parietal pleura covering the right lung.
    *   They run forward in the costal groove, initially lying between the [[pleura]] and the internal intercostal membrane, and then between the internal intercostal muscle and innermost intercostal muscle.
*   **Branches**:
    *   **Dorsal branch**: Supplies the [[spinal cord]], vertebrae, and dorsal musculature.
    *   **Collateral intercostal branch**: Arises near the angle of the rib, descends to run along the superior border of the rib below, and anastomoses with the lower anterior intercostal artery.
    *   **Muscular branches**: Supply the intercostal muscles, pectoral muscles, and [[serratus anterior]].
    *   **Lateral cutaneous branch**: Pierces the wall to accompany the lateral cutaneous nerve.
    *   **Mammary branches**: Given off from the 2nd, 3rd, and 4th arteries to supply the mammary gland (enlarging significantly during lactation).
    *   **Right bronchial artery**: Uniquely arises from the 3rd right posterior intercostal artery.

### Anterior Intercostal Arteries
These arteries are present only in the upper 9 intercostal spaces, with two arteries located in each space. 

*   **Origin**:
    *   **Upper 6 spaces**: Arise as lateral branches from the [[internal thoracic artery]].
    *   **7th, 8th, and 9th spaces**: Arise from the [[musculophrenic artery]].
*   **Course and Anastomosis**:
    *   They pass laterally to end at the costochondral junction where they anastomose directly with the corresponding posterior intercostal arteries and their collateral intercostal branches.

### The Internal Thoracic Artery (Internal Mammary Artery)
The internal thoracic artery is the primary source of anterior thoracic blood supply.
*   **Origin**: Arises from the inferior aspect of the first part of the subclavian artery, approximately 2 cm above the sternal end of the [[clavicle]].
*   **Course**: Descends almost vertically, passing posterior to the clavicle, brachiocephalic vein, and the first six costal cartilages, positioned roughly 1 cm lateral to the margin of the [[sternum]]. 
*   **Termination**: Ends in the 6th intercostal space by dividing into its terminal branches: the [[superior epigastric artery]] and the musculophrenic artery.
*   **Key Branches**: Include the pericardiacophrenic artery (which accompanies the [[phrenic nerve]]), mediastinal branches, anterior intercostal arteries, and perforating branches (which supply the mammary gland and [[pectoralis major]]).

### Summary of Intercostal Artery Origins
| Artery Type | Intercostal Space | Origin |
| :--- | :--- | :--- |
| **Posterior Intercostal Artery** | 1st - 2nd | Superior intercostal artery (from costocervical trunk) |
| **Posterior Intercostal Artery** | 3rd - 11th | Descending thoracic aorta |
| **Anterior Intercostal Artery** | 1st - 6th | Internal thoracic artery |
| **Anterior Intercostal Artery** | 7th - 9th | Musculophrenic artery |

### Clinical Anatomy
*   **Paracentesis thoracis (Pleural Tapping)**: For the aspiration of fluid from the pleural cavity, the procedure is typically performed in the 8th intercostal space in the midaxillary line. The needle is inserted close to the **upper border of the lower rib** to avoid injury to the primary neurovascular bundle located in the costal groove at the lower border of the upper rib.
*   **Coarctation of the aorta (Post-Ductal)**: In this condition, blood flow reverses to bypass the obstruction, flowing from the anterior intercostal artery into the posterior intercostal artery and down into the descending thoracic aorta. This creates thick, engorged, tortuous arteries that lead to characteristic **rib notching** observable on X-rays.
*   **Coronary Artery Bypass Grafting (CABG) & Reconstruction**: The internal thoracic artery is highly favoured for CABG procedures due to its excellent long-term patency. The perforating branches of this artery are also heavily utilized as vascular pedicles in free flap transfers for breast reconstruction (e.g., TRAM flaps).
*   **Catheter embolization**: Severe bleeding from a posterior intercostal artery (usually due to blunt trauma and rib fractures) can be managed via interventional radiology. A catheter is guided from the [[femoral artery]] to the [[thoracic aorta]] to superselectively embolize the bleeding vessel.

### Mnemonic
To remember the top-to-bottom arrangement of the neurovascular bundle in the costal groove:
**VAN**
*   **V** - Intercostal Vein (Superior-most)
*   **A** - Intercostal Artery
*   **N** - Intercostal Nerve (Inferior-most)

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
