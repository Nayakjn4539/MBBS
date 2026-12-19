---
status: pending
tags: []
subject: Anatomy
topic: Thorax Bones
up: 428
---

# First Rib

### Identification and Peculiarities
The first rib is classified as an atypical rib. It is uniquely the shortest, broadest, and most curved rib in the thoracic cage. Unlike typical ribs, its shaft is not twisted and it completely lacks a costal groove. It is flattened from above downwards, meaning it presents with upper and lower surfaces, and outer and inner borders.

### Features of the First Rib
**Anterior End**
The anterior end is noticeably larger and thicker than that of other ribs. It is continuous with the first costal cartilage, contributing to the primary cartilaginous joint with the manubrium of the [[sternum]]. 

**Posterior End**
The posterior or vertebral end comprises three distinct parts: the head of the rib, the neck of the rib, and the tubercle.
*   **Head**: Small and rounded, it bears a single articular facet that articulates exclusively with the body of the first thoracic vertebra.
*   **Neck**: Rounded in shape and directed laterally, upwards, and backwards.
*   **Tubercle**: Large and prominent, it coincides with the angle of the rib. It articulates with the transverse process of the first thoracic vertebra to form the [[costotransverse joint]].

**Shaft (Body)**
*   **Upper surface**: Marked by two shallow grooves that are separated near the inner border by a prominent bony projection called the scalene tubercle.
*   **Lower surface**: Smooth and devoid of a costal groove.
*   **Outer border**: Convex, thick posteriorly, and thin anteriorly.
*   **Inner border**: Concave and provides crucial fascial attachments.

> [!warning] Diagram Alert
> Superior view of the first rib demonstrating the scalene tubercle, grooves for the subclavian vessels, and muscular attachments

### Attachments and Relations of the Upper Surface
The upper surface of the first rib acts as an important bony landmark for the passage of major neurovascular structures entering and exiting the upper limb and neck. 

| Feature / Area | Associated Structure | 
| :--- | :--- | 
| **Anterior Groove** | Lodges the [[subclavian vein]]. |
| **Scalene tubercle** | Provides attachment for the [[scalenus anterior]] muscle. | 
| **Posterior Groove** | Lodges the subclavian artery. |
| **Posterior to arterial groove** | Provides an area for the attachment of the [[scalenus medius]] muscle. |

### Muscular and Fascial Attachments of the Borders
*   **Outer border**: Serves as the origin for the first digitation of the [[serratus anterior]] muscle.
*   **Inner border**: Gives attachment to [[Sibson's fascia]] (also known as the suprapleural membrane), which spans from the transverse process of the seventh cervical vertebra down to the inner margin of the rib.

### Relations of the Neck of the First Rib
The neck of the first rib is situated immediately posterior to the apex of the lung. Several critical structures lie directly anterior to the neck of the rib. 

**Mnemonic:** Remember the structures lying anterior to the neck of the first rib from medial to lateral as **Sympathetic trunk and VAN**.
1.  **[[Sympathetic trunk]]** (Most medial).
2.  **First posterior intercostal vein** (V).
3.  **Superior intercostal artery** (A).
4.  **First thoracic spinal nerve** (N) (Most lateral).

> [!warning] Diagram Alert
> Anterior relations of the neck of the first rib showing the Sympathetic trunk, Posterior intercostal vein, Superior intercostal artery, and First thoracic spinal nerve

### Clinical Anatomy
*   **Cervical Rib**: Occurring in about 0.5% of individuals, an accessory rib attached to the seventh cervical vertebra may articulate directly with the first rib or possess a free end. 
*   **Thoracic Inlet Syndrome**: A cervical rib can exert traction and pressure on the lower trunk of the brachial plexus and the subclavian artery. This compression manifests as paraesthesia or abnormal sensations along the ulnar border of the forearm, accompanied by wasting of the intrinsic muscles of the hand.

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
