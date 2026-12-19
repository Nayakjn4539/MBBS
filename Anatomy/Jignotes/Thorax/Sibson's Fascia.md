---
status: pending
tags: []
subject: Anatomy
topic: Thorax
up: 443
---

# Sibson's Fascia

### Sibson's Fascia (Suprapleural Membrane)

**Definition & Nature**
*   Sibson's Fascia, also known as the suprapleural membrane, is a dense fascial layer located at the superior thoracic aperture (thoracic inlet).
*   It serves as a strong, tent-like plane of separation between the lower neck and the thorax. 
*   Morphologically and developmentally, it represents the fibrous, degenerated remains of the [[scalenus medius]] muscle (or spreading muscular fibers of the scaleni muscles).

**Anatomical Attachments**
The membrane assumes a triangular shape over the apex of the lung and has distinct attachments to the bony framework of the [[thoracic inlet]].

| Aspect | Anatomical Attachment |
| :--- | :--- |
| **Posterior (Apex)** | Attached to the anterior border of the transverse process of the seventh cervical vertebra (C7). |
| **Anterior (Base)** | Attached to the inner border/margin of the [[first rib]] and its corresponding costal cartilage. |

> [!warning] Diagram Alert
> illustration showing the cervical vertebra C7, the first rib, and the tent-like suprapleural membrane stretching between them to form the roof of the thoracic cavity

**Anatomical Relations**
*   **Inferiorly:** It covers the dome-shaped [[cervical pleura]], which perfectly encloses the apex of the [[lung]].
*   **Superiorly:** It effectively separates the cervical pleura below from the overlying neurovascular structures of the root of the neck, specifically the subclavian artery and [[subclavian vein]].
*   **Superficial Coverage:** The fascia is covered and structurally strengthened by a few spreading muscular fibres derived from the adjacent scaleni muscles.

**Functional Significance**
*   **Mechanical Support:** By capping the superior thoracic aperture, it provides rigidity to the thoracic inlet, preventing the cervical pleura and the lung apex from ballooning or puffing upward into the soft tissues of the neck during instances of elevated intrathoracic pressure (e.g., forced expiration, coughing).
*   **Protective Barrier:** It acts as a crucial physical partition, protecting the delicate cervical pleura from friction or compression by the overlying subclavian vessels. 

> **Mnemonic:** 
> **S**ibson's **S**tretches **S**ecurely: **C**ervical **S**even to **F**irst **R**ib!
> (*S*ibson's *S*uprapleural membrane *S*ecures the lung apex; attaching posteriorly to the *C7* transverse process and anteriorly to the *1st Rib*).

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
