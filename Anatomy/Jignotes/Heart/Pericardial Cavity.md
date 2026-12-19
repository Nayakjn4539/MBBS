---
status: pending
tags: []
subject: Anatomy
topic: Heart
up: 514
---

# Pericardial Cavity

The pericardial cavity is a potential space enclosed between the parietal layer and the visceral layer (epicardium) of the [[serous pericardium]]. It is located within the middle mediastinum of the thoracic cavity.

#### Embryological Development
*   **Origin:** The pericardial cavity is a derivative of the intraembryonic coelom.
*   **Rotation:** During the formation of the embryonic head fold, the heart tube and the pericardial cavity undergo a 180° rotation. 
*   **Invagination:** As the heart develops, it invaginates into the serous sac without causing any breach in its continuity. This process forms the visceral and parietal layers of the serous pericardium that enclose the cavity.

#### Contents
*   Normally, the pericardial cavity contains only a very thin layer of serous fluid, approximately 15 mL in volume.
*   This fluid acts as a vital lubricant, allowing the visceral pleura (epicardium) covering the heart to slide freely and frictionlessly against the parietal pleura during the continuous rhythmic movements of the heart.

> [!warning] Diagram Alert
> sagittal section of the heart showing the reflections of the serous pericardium to form the transverse and oblique pericardial sinuses

#### Pericardial Sinuses
The reflections of the serous pericardium around the roots of the great vessels create two highly important anatomical recesses or sinuses within the pericardial cavity: the transverse sinus and the oblique sinus.

**1. Transverse Sinus**
*   **Definition:** A continuous space or tubular passage located between the arterial and venous ends of the developing heart.
*   **Boundaries:**
    *   *Anteriorly:* Ascending aorta and pulmonary trunk.
    *   *Posteriorly:* Superior vena cava.
    *   *Inferiorly:* [[left atrium]].
*   **Clinical/Surgical Significance:** During cardiac surgery, the transverse sinus is used to pass a ligature around the aorta and pulmonary trunk to clamp them and isolate the arterial outflow.

**2. Oblique Sinus**
*   **Definition:** A blind recess (cul-de-sac) closed superiorly and situated posterior to the left atrium.
*   **Boundaries:**
    *   *Anteriorly:* Left atrium.
    *   *Posteriorly:* Esophagus.
    *   *Right:* Right pair of pulmonary veins and inferior vena cava.
    *   *Left:* Left pair of pulmonary veins.
*   **Functional Significance:** It provides an expansion space, allowing the left atrium to distend during venous return without compressing the underlying esophagus, thereby preventing dysphagia.

| Feature | Transverse Sinus | Oblique Sinus |
| :--- | :--- | :--- |
| **Shape/Type** | Horizontal tubular passage | Blind cul-de-sac (closed above) |
| **Location** | Between the arterial and venous great vessels | Posterior to the left atrium |
| **Anterior Boundary** | Ascending aorta and pulmonary trunk | Left atrium |
| **Posterior Boundary**| Superior vena cava | Esophagus |
| **Clinical Relevance**| Siting for surgical ligature of the aorta/pulmonary trunk | Allows left atrial expansion to prevent dysphagia |

*Mnemonic for Transverse Sinus Boundaries:*
**A**lways **P**rotect **T**he **S**uperior **V**ena **C**ava!
(**A**orta & **P**ulmonary **T**runk are anterior, **S**uperior **V**ena **C**ava is posterior).

#### Clinical Anatomy

*   **Pericarditis:** An inflammatory condition of the pericardium, commonly caused by viral or bacterial infections. Chronic inflammation can lead to abnormal thickening of the sac (constrictive pericarditis), which impairs heart expansion and leads to heart failure.
*   **cardiac tamponade:** Because the fibrous pericardium is a relatively fixed structure that cannot easily expand, a rapid accumulation of excess fluid or blood (haemopericardium) within the pericardial cavity drastically compresses the heart. This restricts ventricular filling and is a life-threatening emergency.
*   **Pericardiocentesis:** A procedure to aspirate fluid or blood from the pericardial cavity.
    *   *Subxiphoid Approach (Preferred):* A needle is inserted into the angle between the xiphisternum and the left costal margin, angled at 45° and directed upwards and backwards toward the left shoulder.
    *   *Parasternal Approach:* The needle can be passed in the left 4th or 5th intercostal space just lateral to the sternum. Care must be taken to stay close to the sternal margin to avoid injuring the internal thoracic artery.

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
