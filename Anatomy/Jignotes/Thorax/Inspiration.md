---
status: pending
tags: []
subject: Anatomy
topic: Thorax
up: 447
---

# Inspiration

### Mechanics of Inspiration

**Basic Principles of Inspiration**
Inspiration is an active physiological process that relies on the expansion of the Thoracic cavity. 
* Acting together, the muscles of respiration and the Thoracoabdominal diaphragm contract to increase the overall Intrathoracic volume.
* This expansion creates a negative pressure within the Pleural space.
* The resulting reduction in Intra-alveolar pressure prompts the flow of air down the pressure gradient, through the respiratory tract, and into the [[Alveoli]] where gaseous exchange occurs.

> [!warning] Diagram Alert
> flowchart showing the sequence of events from muscle contraction and intrathoracic volume increase to the influx of air into the lungs

### Muscles of Inspiration
The muscular effort required for inspiration depends on whether the breathing is quiet (at rest) or forced (in respiratory distress or vigorous exercise).

* **Primary Muscles (Quiet Inspiration):**
  * **Thoracoabdominal diaphragm:** The chief muscle of quiet respiration. Contraction of its muscular fibers flattens its domes and pulls the central tendon downward.
  * **[[External intercostal muscles]]:** Their fibers run downward and medially. Their contraction elevates the [[Ribs]], assisting in expanding the chest wall.

* **Accessory Muscles (Forced/Deep Inspiration):**
  * **[[Sternocleidomastoid]]:** Elevates the [[Sternum]].
  * **Scalene muscles** (anterior, medius, and posterior): Elevate the first two ribs.
  * **[[Pectoralis minor]]** and **[[Serratus anterior]]:** When the arms and Scapulae are fixed, these muscles reverse their usual action to pull forcefully on the ribs and expand the chest.
  * **[[Latissimus dorsi]]:** Can assist in deep inspiration by pulling the trunk upward and outward when the arms are fixed.

*Mnemonic for Accessory Muscles of Inspiration:* **"S-S-P-P"** 
**S**calenes, **S**ternocleidomastoid, **P**ectorals, **P**osture (fixing the arms allows Latissimus and Serratus to work).

### Dimensional Changes of the Thoracic Cavity
The expansion of the Thoracic cage occurs simultaneously across three distinct anatomical planes to maximize air intake.

#### 1. Vertical Diameter
* Increased primarily by the contraction and descent of the Thoracoabdominal diaphragm.
* At rest, the domes of the diaphragm arch high into the Thorax. During inspiration, the descent of the diaphragm substantially increases the vertical dimension of the cavity.
* *Note:* The Inferior vena caval opening located within the central tendon dilates during this descent, which simultaneously allows for increased venous return to the [[Heart]].

#### 2. Anteroposterior (AP) Diameter
* Increased via the **Pump-handle movement**.
* This movement primarily involves the upper ribs (2nd to 6th ribs).
* As the ribs elevate at the Costovertebral joints, their anterior ends push the Sternum forward and upward. This dramatically expands the chest from front to back.

#### 3. Transverse Diameter
* Increased via the **Bucket-handle movement**.
* This movement primarily involves the lower ribs (7th to 10th ribs).
* The lateral-most parts of the rib shafts elevate, swinging outward and upward like the handle of a bucket, thereby widening the lateral (side-to-side) dimension of the thorax.

| Movement Type | Diameter Increased | Primary Ribs Involved | Mechanism |
| :--- | :--- | :--- | :--- |
| **Pump-handle movement** | Anteroposterior | Upper ribs (2nd–6th) | Elevation of anterior rib ends pushes the Sternum forward and upward. |
| **Bucket-handle movement** | Transverse | Lower ribs (7th–10th) | Elevation of lateral rib shafts swings them outward and upward. |

> [!warning] Diagram Alert
> drawing illustrating the pump-handle movement of the sternum and the bucket-handle movement of the ribs during inspiration

### Clinical Anatomy & Applied Concepts

* **Orthopneic Posture in Dyspnea:** 
  Patients suffering from severe shortness of breath or [[Bronchial asthma]] naturally assume a sitting posture, leaning forward with their arms fixed on their knees or a table. 
  * *Reasoning:* The Thoracoabdominal diaphragm is at its lowest position while sitting, minimizing the effort required for it to descend during inspiration. Fixing the arms stabilizes the Scapulae, allowing the accessory muscles (like the Serratus anterior and Pectoralis minor) to pull effectively on the ribs and drastically aid ventilation.
* **Paradoxical respiration:** 
  Typically seen in chest trauma resulting in a Flail chest (multiple rib fractures). Normally, the chest wall expands outward during inspiration. In paradoxical respiration, the negative Intrathoracic pressure violently sucks the freely mobile, fractured rib segments *inward* during inspiration, severely compromising lung expansion and ventilation. 
* **[[Pneumothorax]]:** 
  If a fractured rib tears the underlying Parietal pleura, air can enter the Pleural cavity. This eliminates the necessary negative pressure required for inspiration, leading to the collapse of the underlying lung due to its own elastic recoil.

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
