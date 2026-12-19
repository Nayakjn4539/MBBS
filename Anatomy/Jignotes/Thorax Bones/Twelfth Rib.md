---
status: pending
tags: []
subject: Anatomy
topic: Thorax Bones
up: 432
---

# Twelfth Rib

### General Characteristics of the Twelfth Rib

The twelfth rib is the most inferior bone of the thoracic cage and is classified as both an atypical rib and a floating rib (or vertebral rib). Unlike the true ribs, its anterior end is completely free, pointed, and does not articulate with the [[sternum]] or the costal arch; it is simply capped by a tiny piece of costal cartilage.

### Unique Morphological Features

The twelfth rib differs significantly from typical ribs because it lacks several standard osseous landmarks.

- **Head:** Contains a single, large, complete circular articular facet that articulates exclusively with the body of the T12 vertebra.
- **Absence of structures:** It completely lacks a neck and a tubercle.
- **Shaft:** The shaft is short, thin, and narrow.
- **Angle and Groove:** It possesses no distinct angle and the costal groove is either absent or extremely poorly defined.

> [!warning] Diagram Alert
> anterior and posterior views of the twelfth rib highlighting bony landmarks and muscle attachments

### Attachments of the Twelfth Rib

The surfaces of the twelfth rib serve as critical attachment points for muscles of the posterior abdominal wall, thorax, and back.

**Mnemonic for External Surface Attachments:**
**"L E S S"**

- **L**atissimus dorsi
- **E**xternal oblique / **E**rector spinae / **E**xternal intercostal
- **S**erratus posterior inferior
- **S**hort (Levator costae)

| Surface                          | Muscle and Ligament Attachments                                                                                                                                                                |
| :------------------------------- | :--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Internal (Anterior) Surface**  | • [[Quadratus lumborum]] (lower border) <br> • Respiratory diaphragm <br> • Internal intercostal muscle <br> • Costotransverse ligament (near the head)                            |
| **External (Posterior) Surface** | • [[Latissimus dorsi]] <br> • External abdominal oblique <br> • Serratus posterior inferior <br> • External intercostal muscle <br> • Levator costae <br> • Erector spinae |

_Note: A portion of the internal surface is directly covered by the endothoracic fascia and the costal part of parietal pleura._

### Anatomical Relations

The spatial relationships of the twelfth rib are of immense surgical and clinical importance, bridging the thoracic cavity and the abdominal cavity.

- **Pleural Relations:** The lower border of the parietal pleura (the costodiaphragmatic line of pleural reflection) crosses the twelfth rib at the lateral border of the sacrospinalis muscle. The medial half of the rib is related to the pleural cavity, while the lateral half is completely free of it.
- **Renal Relations:** The anterior (internal) surface of the twelfth rib lies posterior to the [[kidneys]]. It is separated from the superior pole of the [[kidney]] by the [[diaphragm]] and the [[pleura]].

### Clinical Anatomy: Renal Surgery

- During surgical exposure of the kidney from the posterior approach, the twelfth rib is occasionally resected to gain adequate access to the renal space.
- The anatomical order of structures from anterior to posterior at this site is the diaphragm, pleura, and rib.
- **Surgical Pitfall:** If the twelfth rib is congenitally absent or abnormally short, the [[eleventh rib]] might be mistaken for the twelfth. Resecting the eleventh rib under this false assumption drastically increases the risk of inadvertently opening the pleural cavity. This can lead to a [[pneumothorax]], requiring emergency management.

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
