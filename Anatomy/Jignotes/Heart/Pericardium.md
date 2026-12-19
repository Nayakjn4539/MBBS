---
status: pending
tags: []
subject: Anatomy
topic: Heart
up: 511
---

# Pericardium

### Anatomy of the Pericardium

The pericardium is a fibroserous sac that completely encloses the heart and the roots of the great vessels. It is topographically situated within the middle mediastinum. 

> [!warning] Diagram Alert
> layers of the pericardium and the formation of pericardial sinuses

#### Layers of the Pericardium
The pericardium is structurally divided into two major components: an outer fibrous layer and an inner serous layer. 

**1. [[Fibrous pericardium]]**
This is the tough, outer connective tissue layer that limits the excessive expansion of the heart.
*   **Apex:** Blends continuously with the adventitia of the great vessels (ascending aorta, pulmonary trunk, and superior vena cava).
*   **Base:** Broad and inseparably blended with the central tendon of the diaphragm.
*   **Anterior Relations:** Connected to the upper and lower ends of the sternum body by the weak superior and inferior sternopericardial ligaments. 
*   **Posterior Relations:** Related to the principal bronchi, the esophagus with its surrounding nerve plexus, and the descending thoracic aorta.
*   **Development:** It develops embryologically from the septum transversum.

**2. [[Serous pericardium]]**
This is a closed, double-layered serous sac invaginated by the developing heart tube. It consists of:
*   **Parietal Layer:** Adherent to the inner surface of the fibrous pericardium.
*   **Visceral Layer (Epicardium):** Adherent to the outer surface of the heart muscle. 
*   **Pericardial Cavity:** The potential space between the parietal and visceral layers of the serous pericardium. It contains a small amount of serous fluid that acts as a lubricant to reduce friction during the vigorous movements of the beating heart.

#### Contents of the Pericardium
The pericardial sac houses the following vital structures:
*   Heart with its cardiac vessels and nerves
*   Ascending aorta
*   Pulmonary trunk
*   Lower half of the superior vena cava (SVC)
*   Terminal part of the inferior vena cava (IVC)
*   Terminal parts of the four pulmonary veins

#### Pericardial Sinuses
During the folding of the embryonic heart tube, reflections of the serous pericardium form distinct cul-de-sacs or sinuses.

| Sinus | Boundaries & Relations | Functional & Clinical Significance |
| :--- | :--- | :--- |
| **Transverse pericardial sinus** | **Anterior:** Ascending aorta and pulmonary trunk <br> **Posterior:** Superior vena cava <br> **Inferior:** Left atrium | A continuous space between the arterial and venous tubes of the heart. It is used surgically to pass a ligature around the aorta and pulmonary trunk during cardiac procedures. |
| **Oblique pericardial sinus** | **Right:** Right pulmonary veins and inferior vena cava <br> **Left:** Left pulmonary veins <br> **Anterior:** Left atrium <br> **Posterior:** Esophagus | A blind-ending cul-de-sac. It provides critical extra space for the unhindered expansion of the left atrium during the cardiac cycle. |

*Mnemonic for Transverse Sinus boundaries:* **A**rteries **A**nterior, **V**eins **V**ertically behind! (Aorta/Pulmonary trunk are anterior, SVC is posterior).

#### Neurovascular Supply
*   **Arterial Supply:** The fibrous and parietal serous layers are supplied largely by the pericardiacophrenic artery, which is a branch of the internal thoracic artery.
*   **Nerve Supply:** 
    *   *Fibrous and Parietal pleura:* Innervated by the phrenic nerve (C3, C4, C5), carrying sensory fibers, making these layers sensitive to pain.
    *   *Visceral pleura (Epicardium):* Innervated by the autonomic nervous system, primarily via the vagus nerve and sympathetic trunks, making it relatively insensitive to somatic pain.

#### Clinical Anatomy

*   **Pericarditis:** An inflammatory condition of the pericardium caused by viral or bacterial infections, systemic illnesses, or post-myocardial infarction. Abnormal thickening of the sac (constrictive pericarditis) can compress the heart, impairing function and resulting in heart failure.
*   **Cardiac tamponade:** The fibrous pericardium is a relatively fixed and inelastic structure. A rapid accumulation of excess fluid or blood (hemopericardium) within the pericardial sac severely compresses the heart chambers, restricting venous return and lowering cardiac output.
*   **Pericardiocentesis:** The procedure used to aspirate excess fluid from the pericardial cavity. The needle is typically inserted via a subxiphoid approach in the angle between the xiphisternum and the left costal margin, angled at 45 degrees, and directed towards the patient's left shoulder. Alternatively, the needle can be introduced through the left 4th or 5th intercostal spaces just lateral to the sternum, exploiting the cardiac notch where the pleura deviates.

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
