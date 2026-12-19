---
status: pending
tags: []
subject: Anatomy
topic: Lungs
up: 508
---

# Pulmonary Arteries

The pulmonary arteries are massive paired vessels responsible for transporting Deoxygenated blood from the right ventricle of the heart to the lungs for oxygenation. They are the terminal branches of the [[Pulmonary trunk]]. 

#### Origin and General Course
*   The pulmonary trunk bifurcates into the right and left pulmonary arteries beneath the concavity of the aortic arch, at the level of the sternal angle.
*   **Right Pulmonary Artery:** Courses to the right, passing posterior to the ascending aorta and superior vena cava to reach the right lung.
*   **Left Pulmonary Artery:** Longer than its right counterpart, it travels horizontally to the left, anterior to the descending aorta, and may branch before fully entering the hilum.

#### Relations at the [[Hilum of lung]]
The position of the pulmonary artery in relation to the main bronchi and pulmonary veins differs significantly between the right and left lungs. 

| Feature | Right Lung Hilum | Left Lung Hilum |
| :--- | :--- | :--- |
| **Superior to Inferior Relation** | Eparterial bronchus ➔ **Pulmonary artery** ➔ Hyparterial bronchus ➔ Inferior pulmonary vein | **Pulmonary artery** ➔ Principal bronchus ➔ Inferior pulmonary vein |
| **Anterior to Posterior Relation** | Pulmonary veins (anterior) ➔ **Pulmonary artery** (middle) ➔ Bronchi (posterior) | Pulmonary veins (anterior) ➔ **Pulmonary artery** (middle) ➔ Bronchus (posterior) |

**Mnemonic:** To easily recall the position of the pulmonary artery relative to the principal bronchus at the hilum, remember **RALS**:
*   **R**ight = **A**nterior (and strictly in the middle between the eparterial and hyparterial bronchi).
*   **L**eft = **S**uperior (sits above the left main bronchus).

> [!warning] Diagram Alert
> Hilum of right and left lungs showing the arrangement of pulmonary arteries, veins, and bronchi

#### Intrapulmonary Course and Branching
*   **Segmental Supply:** As the pulmonary arteries enter the lung parenchyma, they closely accompany the bronchial tree. 
*   **Positioning:** The branches of the pulmonary artery consistently lie **dorsolateral** (posterior and lateral) to the corresponding bronchus.
*   **Vascular Independence:** Because the artery perfectly follows the bronchial divisions, every single bronchopulmonary segment receives its own dedicated, separate arterial branch. (Note: This is in contrast to pulmonary veins, which run in intersegmental planes and drain multiple segments).

#### Anastomoses
*   Within the lung tissue, there are precapillary anastomoses between the pulmonary arteries and the bronchial arteries (which supply nutrition to the lung tissue). 
*   These connections naturally enlarge to provide collateral circulation if one of the vascular pathways becomes obstructed by disease.

#### Clinical and Applied Anatomy
*   **Unilateral Absence of a Pulmonary Artery:** A rare congenital anomaly wherein a patient is born with only one functioning pulmonary artery. The lung volume and anatomy initially appear normal at birth, but revascularization is required before 6 months of age to prevent lung hypoplasia.
*   **Left Pulmonary Artery Sling:** A congenital vascular anomaly where the left pulmonary artery arises abnormally from the *right* pulmonary artery. It travels posteriorly over the right main bronchus and hooks between the trachea and the esophagus, severely compressing them and leading to significant tracheobronchial stenosis.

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
