---
status: pending
tags: []
subject: Anatomy
topic: Thorax Bones
up: 425
---

# Vertebrosternal Ribs

### Vertebrosternal Ribs (True Ribs)

**Definition and Extent**
The vertebrosternal ribs represent the first seven pairs of [[ribs]] in the thoracic skeleton. They are designated as "true ribs" because their anterior ends articulate directly with the [[sternum]] via their own distinct costal cartilages. 

**Classification Based on Morphology**
Among the seven pairs of vertebrosternal ribs, they are further subdivided based on their anatomical features into typical and atypical ribs:

*   **[[Atypical Ribs]] (1st and 2nd pairs)**
    *   **[[First Rib]]**: The shortest, broadest, and most acutely curved rib. Its shaft is flattened from above downwards (presenting superior and inferior surfaces) and is not twisted. It lacks a costal groove. The superior surface features a scalene tubercle on its inner margin, separating an anterior groove for the [[subclavian vein]] and a posterior groove for the subclavian artery. Its rib head possesses only a single articular facet corresponding to the first thoracic vertebra (T1).
    *   **[[Second Rib]]**: Transitional in morphology. It is twice the length of the first rib. Its shaft is not twisted but features a prominent rough tuberosity on its outer surface for the attachment of the serratus anterior muscle.
*   **[[Typical Ribs]] (3rd to 7th pairs)**
    *   These ribs possess a well-defined anterior end, posterior end, and a curved, twisted shaft.
    *   **Posterior End**: Comprises a rib head (with two articular facets separated by a transverse crest), a rib neck, and a rib tubercle. The tubercle features a medial articular facet for the transverse process of the corresponding vertebra and a lateral non-articular area for ligament attachment.
    *   **Shaft**: Convex outward, featuring a thin, sharp lower border and a rounded upper border. The internal surface houses the costal groove along its inferior aspect.

> [!warning] Diagram Alert
> anterior, posterior, and superior views illustrating the morphological differences between typical and atypical vertebrosternal ribs

**Vascular and Neural Relations**
Within the typical vertebrosternal ribs, the costal groove provides a protective pathway for the intercostal neurovascular bundle. 
*   **Mnemonic:** To remember the arrangement of structures in the costal groove from superior to inferior, use **VAN**:
    *   **V** - Posterior intercostal vein
    *   **A** - Posterior intercostal artery
    *   **N** - Intercostal nerve

**Articulations and Joints**
The vertebrosternal ribs participate in several key articulations crucial for the stability and dynamic mobility of the thoracic cage:

| Joint Name | Articulating Structures | Joint Classification |
| :--- | :--- | :--- |
| **Costovertebral Joints** | Rib head and the body of the corresponding thoracic vertebra (and the vertebra above for typical ribs). | Synovial joint (Plane variety) |
| **Costotransverse Joints** | Rib tubercle and the transverse process of the corresponding thoracic vertebra. | Synovial joint (Plane variety) |
| **Costochondral Joints** | Anterior end of the rib shaft and the lateral end of the costal cartilage. | Primary cartilaginous joint (Synchondrosis) |
| **Sternocostal Joints** | Medial end of the costal cartilage and the lateral border of the sternum. | First rib: Primary cartilaginous joint <br> 2nd to 7th ribs: Synovial joint (Plane variety) |

**Role in Respiration**
The vertebrosternal ribs play a critical mechanical role in respiration, particularly during inspiration:
*   **Pump-handle movement**: The elevation and depression of the anterior ends of the upper ribs cause the sternum to move upward and forward. Because the anterior ends of these ribs are normally inferior to their posterior ends, elevating them pushes the sternum anteriorly, which significantly increases the anteroposterior diameter of the thoracic cavity.

> [!warning] Diagram Alert
> sagittal cross-section demonstrating the pump-handle movement of the sternum and vertebrosternal ribs during inspiration

**Applied Anatomy and Clinical Significance**
*   **Rib Fractures**: Ribs are mechanically weakest at their angles and are vulnerable to direct or indirect trauma. Fractures can tear the underlying parietal pleura and endothoracic fascia. This allows air to enter the pleural cavity, resulting in a [[pneumothorax]] where the lung collapses due to its own elastic recoil.
*   **Rachitic Rosary**: Seen in pediatric patients with [[rickets]] (vitamin D deficiency causing inadequate bone matrix mineralization). The costochondral junctions of the vertebrosternal ribs become enlarged and prominent due to the deposition of unmineralized matrix, creating a bead-like appearance along the anterior chest wall.
*   **Flail Chest**: If multiple contiguous ribs suffer double fractures, the disconnected segment loses its structural integrity. It undergoes paradoxical respiration—being pulled inward during inspiration and pushed outward during expiration.
*   **Thoracic Inlet Syndrome**: While not a true vertebrosternal rib, an anomalous cervical rib attached to the seventh cervical vertebra (C7) can sit just superior to the first rib. This anomaly can compress the lower trunk of the brachial plexus and the subclavian artery, leading to ischemic pain, wasting of the small muscles of the hand, and sensory paresthesia.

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
