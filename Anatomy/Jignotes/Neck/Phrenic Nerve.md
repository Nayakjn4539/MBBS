---
status: pending
tags: []
subject: Anatomy
topic: Neck
up: 1123
---
# Phrenic Nerve

#### Origin and Root Value
*   The phrenic nerve arises from the [[cervical plexus]].
*   The main root value is **C4**, but it also receives significant contributions from the **C3** and **C5** ventral rami.

#### Course and Relations in the Neck
*   **Descent:** The nerve descends in the neck lying on the anterior surface of the [[scalenus anterior]] muscle.
*   **Fascial Covering:** It is securely bound to the muscle by the prevertebral fascia, which covers the nerve and separates it from the sternocleidomastoid muscle and the lateral part of the carotid sheath. 
*   **Thoracic Inlet:** As it prepares to enter the thorax, the phrenic nerve crosses medially, passing anterior to the internal thoracic artery. 
*   **Asymmetry at the Root of the Neck:**
    *   *Right Phrenic Nerve:* Crosses the 2nd part of the right subclavian artery.
    *   *Left Phrenic Nerve:* Crosses the 1st part of the left subclavian artery.

#### Course in the Thorax
Upon entering the thorax, the nerve passes **anterior to the hilum** (root) of the lung. There are distinct anatomical differences between the right and left nerves as they descend toward the diaphragm:

| Feature | Right Phrenic Nerve | Left Phrenic Nerve |
| :--- | :--- | :--- |
| **Length & Orientation** | Shorter, more vertical, and deeply placed. | Longer, oblique, and less deeply placed. |
| **Vascular Relations** | Runs along the right side of the venous system (e.g., superior vena cava). | Runs along the left side of the arterial system (e.g., arch of aorta). |
| **Diaphragmatic Entry** | Passes directly through the vena caval opening of the diaphragm at T8. | Pierces the muscular part of the left cupola of the diaphragm. |

#### Branches and Distribution
The phrenic nerve is a mixed nerve, containing both motor and sensory fibers:
*   **Motor Supply:** It provides the *sole* motor nerve supply to its corresponding half of the [[diaphragm]].
*   **Sensory Supply:** It carries sensory fibers from:
    *   The mediastinal pleura and the central part of the diaphragmatic pleura.
    *   The fibrous pericardium.
    *   The parietal peritoneum underlying the diaphragm.

#### Surface Marking
The course of the phrenic nerve in the neck can be mapped on the surface by drawing a line connecting two specific points:
1.  **Point 1:** On the side of the neck at the level of the upper border of the thyroid cartilage, 3.5 cm lateral to the median plane.
2.  **Point 2:** At the medial end of the clavicle.

#### Accessory Phrenic Nerve
*   In some individuals, an accessory phrenic nerve arises as a branch from the nerve to the subclavius (C5).
*   It descends lateral to the main phrenic nerve and may pass anterior or posterior to the subclavian vein. 
*   It typically joins the main phrenic nerve near the first rib, though occasionally the union occurs lower down, below the root of the lung.

#### Clinical Anatomy
*   **Referred Pain:** Irritation of the phrenic nerve (e.g., from inflammation of the peritoneum under the diaphragm or the pericardium) causes [[referred pain]] that is felt at the tip of the shoulder. This occurs because the supraclavicular nerves, which supply the skin over the shoulder, share the same spinal root values (C3, C4) as the phrenic nerve.
*   **Nerve Compression:** A large mass or tumor situated in the hilum of the lung that expands anteriorly can compress and damage the phrenic nerve. Clinically, this presents on a chest radiograph as an abnormally elevated hemi-diaphragm on the affected side due to paralysis.

***

**Mnemonic:** 
*C3, 4, 5 keeps the diaphragm alive!* (Recalls the root value of the phrenic nerve which provides the vital motor supply to the diaphragm).

> [!warning] Diagram Alert
> course and relations of the phrenic nerve in the neck and thorax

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
