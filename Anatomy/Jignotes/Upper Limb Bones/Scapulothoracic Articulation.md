---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Bones
up: 295
---

# Scapulothoracic Articulation

**Overview**
The scapulothoracic articulation is a physiological or functional joint rather than a true anatomical synovial joint. It refers to the smooth gliding interface between the anterior surface of the [[scapula]] and the posterior aspect of the thoracic cage. Working in highly coordinated synchronization with the [[sternoclavicular joint]] and the [[acromioclavicular joint]], it forms the functional shoulder girdle which allows for the extensive, multi-planar range of motion of the upper limb.

**Bony Topography and Landmarks**
The scapula is a flat, triangular bone that rests on the posterolateral aspect of the thorax.
*   **Resting Position:** It typically spans from the level of the second to the seventh [[ribs]].
*   **Superior angle:** Palpated at the level of the T2 vertebra.
*   **Inferior angle:** Palpated at the level of the T7 vertebra (a clinical landmark for estimating rib levels and finding the T7 spinous process).
*   **Medial border:** Runs roughly parallel to the vertebral column when the arm is resting in the anatomical position.

> [!warning] Diagram Alert
> posterolateral view of the thoracic cage highlighting the resting position of the scapula overlying ribs two through seven

**The "Articular" Surfaces**
Because the scapulothoracic articulation lacks a traditional joint capsule and articular cartilage, its sliding mechanism relies entirely on muscular and fascial interfaces. The movement takes place within loose areolar tissue spaces between distinct muscle planes:
*   **Anterior structural element:** The subscapularis muscle, which originates from and fills the subscapular fossa on the costal surface of the scapula.
*   **Posterior structural element:** The serratus anterior muscle, which originates from the outer surfaces of the upper eight or nine ribs and inserts on the costal aspect of the medial border of the scapula.

**Movements and Musculature**
Movements of the scapula over the chest wall are complex and generally occur simultaneously with movements at the [[shoulder joint]] (the *scapulohumeral rhythm*). Proper scapular positioning ensures the glenoid cavity is optimally oriented for the head of the humerus. 

| Movement | Description | Principal Muscles |
| :--- | :--- | :--- |
| **Elevation** | Upward/cranial shrugging motion. | Trapezius (upper fibers), [[Levator scapulae]] |
| **Depression** | Downward/caudal motion from an elevated position. | [[Pectoralis minor]], [[Latissimus dorsi]], Trapezius (lower fibers) |
| **Protraction** (*Abduction*) | Forward gliding around the curvature of the chest wall. | [[Serratus anterior]], Pectoralis minor |
| **Retraction** (*Adduction*) | Backward gliding toward the vertebral column (squaring the shoulders). | Trapezius (middle fibers), Rhomboid major, Rhomboid minor |
| **Lateral Rotation** (*Upward Rotation*) | Turning the glenoid cavity upward. Essential for overhead abduction of the arm beyond 90 degrees. | Trapezius (upper and lower fibers), Serratus anterior (lower five digitations) |
| **Medial Rotation** (*Downward Rotation*) | Turning the glenoid cavity downward towards the anatomical position. | Levator scapulae, Rhomboid major, Rhomboid minor, Pectoralis minor |

*Mnemonic for Scapular Protractors:* **"Serratus Saws and Punches"** — The Serratus anterior is heavily utilized by boxers for forward punching motions.
*Mnemonic for Scapular Retractors:* **"Rhomboids Retract"** — The Rhomboid major and Rhomboid minor brace the shoulders backward.

> [!warning] Diagram Alert
> schematic drawing of the posterior thorax showing directional arrows for scapular elevation, depression, protraction, retraction, and rotation

**Clinical Anatomy**
*   **Winging of the scapula:** This results from paralysis of the serratus anterior muscle due to trauma or compression of the long thoracic nerve (roots C5, C6, C7). 
    *   *Clinical Presentation:* The medial border and inferior angle of the scapula become unduly prominent and lift away from the [[thoracic wall]], which becomes especially obvious when the patient pushes forward against a wall.
    *   *Functional Deficit:* Without the lateral rotation provided by the serratus anterior, overhead abduction of the arm beyond 90 degrees is severely impaired.
*   **[[Trapezius muscle]] Paralysis:** Caused by injury to the spinal accessory nerve (CN XI), frequently during surgical procedures in the posterior triangle of the neck (e.g., lymph node biopsy).
    *   *Clinical Presentation:* Results in a drooping shoulder and inability to shrug the shoulder against applied resistance.
*   **Scapulothoracic crepitus (Snapping Scapula Syndrome):** A palpable or audible grating, grinding, or snapping sensation when the scapula glides over the thoracic cage. It is caused by chronic inflammation of the intervening bursae (bursitis), muscular imbalances, or bony abnormalities (such as an exostosis) disrupting the smooth fascial gliding planes.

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
