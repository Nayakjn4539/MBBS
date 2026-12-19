---
status: pending
tags: []
subject: Anatomy
topic: Neck
up: 1125
---
# Cervical Pleura

The cervical pleura (also known as the dome of the pleura or pleural cupula) is the highest portion of the parietal pleura. It forms a dome-like cap over the apex of the lung and extends through the superior thoracic aperture (thoracic inlet) into the root of the neck.

#### Extent and Location
*   **Projection:** It projects upwards into the neck, extending beyond the bony confines of the thoracic cage.
*   **Height:** Its summit reaches up to **2.5 cm (1 inch)** above the medial one-third of the clavicle.
*   **Significance:** Because it extends above the level of the first rib and clavicle, it is highly vulnerable to penetrating injuries in the lower neck.

#### Sibson's Fascia (Suprapleural membrane)
The cervical pleura is strengthened and protected by a dense fascial layer known as the suprapleural membrane or Sibson’s fascia.
*   **Embryological Origin:** It represents the degenerated spreading tendon of the scalenus minimus muscle (or degenerated part of the [[Scalenus anterior]]/medius).
*   **Attachments:** 
    *   *Apex (Superior):* Attached to the tip of the transverse process of the **C7 vertebra**.
    *   *Base (Inferior):* Attached to the inner border of the **first rib** and its costal cartilage.
*   **Functions:** 
    1.  Protects the underlying cervical pleura and the apex of the lung.
    2.  Resists intrathoracic pressure, preventing the cervical pleura from puffing up (ballooning) into the neck during forced expiration or coughing.
    3.  Separates the cervical pleura from the overlying Subclavian artery and vein.

> [!warning] Diagram Alert
> Sagittal and anterior views showing the extent of the cervical pleura above the first rib and its relation to the subclavian vessels and suprapleural membrane

#### Anatomical Relations
The cervical pleura is closely related to several vital neurovascular structures at the root of the neck.

| Aspect | Related Structures |
| :--- | :--- |
| **Anterior / Superior** | Subclavian artery (1st and 2nd parts), Subclavian vein, Scalenus anterior muscle |
| **Posterior** | Neck of the 1st rib, Sympathetic trunk, 1st posterior intercostal vein, Superior intercostal artery, 1st thoracic spinal nerve (T1) |
| **Lateral** | Scalenus medius muscle |
| **Medial** | Trachea, Esophagus, Brachiocephalic trunk (right side), Left common carotid and left subclavian arteries (left side) |

> **Mnemonic for Posterior Relations:**
> The structures related posteriorly to the cervical pleura (resting on the neck of the 1st rib from medial to lateral) can be remembered as **"Chain pulling a VAN"**:
> *   **Chain:** Sympathetic **C**hain (trunk)
> *   **V:** 1st posterior intercostal **V**ein
> *   **A:** Superior intercostal **A**rtery
> *   **N:** 1st thoracic spinal **N**erve (T1)

#### Surface Marking
The cervical pleura is represented on the surface by a curved line forming a dome over the medial one-third of the clavicle. It is drawn using three specific landmarks:
1.  **First point:** At the sternoclavicular joint.
2.  **Second point:** At the junction of the medial and middle thirds of the clavicle.
3.  **Third point (Summit):** Midway between the first two points, curving upwards to reach about **2.5 cm above the clavicle**.

#### Clinical Anatomy

*   **Vulnerability in Neck Injuries:** Since the cervical pleura extends above the clavicle and the first rib, stab wounds or penetrating injuries to the root of the neck can puncture the pleural cavity, leading to a [[Pneumothorax]] (collapse of the lung due to air in the pleural space).
*   **Iatrogenic Injury:** During central venous catheterization (specifically placing a line into the subclavian vein or internal jugular vein), a misdirected needle can inadvertently pierce the cervical pleura and the apex of the lung, producing an iatrogenic pneumothorax.
*   **Apical Lung Tumors (Pancoast Tumor):** A malignant tumor at the apex of the lung can invade the cervical pleura and infiltrate the adjacent posterior structures (the "Chain pulling a VAN"), leading to severe shoulder/arm pain (T1 nerve root involvement) and Horner's syndrome (sympathetic trunk involvement).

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
