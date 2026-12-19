---
status: pending
tags: []
subject: Anatomy
topic: Pelvic Muscles
up: 692
---

# Ischiocavernosus

### Ischiocavernosus Muscle

The **ischiocavernosus** is a paired superficial muscle of the perineum located within the superficial perineal space of the urogenital triangle. It is a specialized muscle that plays a crucial role in male and female sexual function by maintaining the erection of the external genitalia. 

> [!warning] Diagram Alert
> superficial perineal pouch showing the ischiocavernosus bulbospongiosus and superficial transverse perineal muscles

#### Attachments and Innervation

The muscle covers the crura (attached parts of the corpora cavernosa) in both males and females. 

| Feature | Description |
| :--- | :--- |
| **Origin** | Arises from the medial surface of the ischial tuberosity and the adjoining posterior part of the ischiopubic ramus. |
| **Insertion** | The muscle fibers run forwards to end in an aponeurosis that inserts into the sides and under surface of the crus of the penis (in males) or the crus of the [[clitoris]] (in females). |
| **Nerve Supply** | Perineal branch of the [[pudendal nerve]] (S2, S3, S4). |

#### Vascular Supply
*   **Arterial Supply:** Supplied by branches of the internal pudendal artery. The perineal artery specifically courses through the superficial perineal space in the interval between the bulbospongiosus and the ischiocavernosus muscles.
*   **Venous Drainage:** Internal pudendal veins.

#### Actions and Functions
The ischiocavernosus muscle functions identically in both sexes, relative to their respective homologous organs:
*   **In Males:** It compresses the crus of the penis. By doing so, it retards venous return and forces blood forward into the body of the penis, which helps in maintaining the erection. It acts together with the bulbospongiosus and superficial transverse perineal muscles to stabilize the erect penis. 
*   **In Females:** It compresses the crus of the clitoris, retarding venous return to promote and maintain tumescence (erection) of the clitoris.

#### Clinical Anatomy
*   **Pudendal Nerve Injury:** Since the ischiocavernosus is supplied by the pudendal nerve, injuries to this nerve (e.g., during complicated childbirth or pelvic trauma) can lead to weakness of the muscle, contributing to erectile dysfunction in males or reduced clitoral tumescence in females.
*   **Perineal Tears:** During vaginal delivery, severe perineal tears can compromise the musculature of the superficial perineal pouch, occasionally involving the fascial extensions near the ischiocavernosus.

> **Mnemonic:** 
> **ICE** 
> **I**schiocavernosus **C**ompresses for **E**rection.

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
