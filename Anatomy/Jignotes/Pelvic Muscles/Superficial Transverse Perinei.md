---
status: pending
tags: []
subject: Anatomy
topic: Pelvic Muscles
up: 693
---

# Superficial Transverse Perinei

### Superficial Transverse Perinei Muscle

The **superficial transverse perinei** (or superficial transverse perineal muscle) is a narrow muscular slip located within the superficial perineal space of the urogenital triangle. It plays a critical role in providing structural support to the pelvic floor by anchoring the central point of the perineum.

> [!warning] Diagram Alert
> boundaries and contents of the superficial perineal pouch highlighting the superficial transverse perinei muscle

#### Anatomical Attachments and Details
The muscle runs transversely across the posterior aspect of the urogenital triangle, positioned just in front of the anal canal on either side. 

| Feature | Anatomical Description |
| :--- | :--- |
| **Origin** | Medial surface of the ischial ramus |
| **Insertion** | [[perineal body]], where it interlaces with other converging muscles |
| **Nerve Supply** | Perineal branch of the [[pudendal nerve]] |
| **Action** | Steadies and fixes the perineal body, providing a firm central base for the action of other pelvic and perineal muscles |

#### Key Anatomical Relations
*   **Superficial Perineal Pouch:** The muscle lies entirely within this fascial compartment, which is bounded deeply by the perineal membrane and superficially by Colles' fascia (the membranous layer of superficial perineal fascia).
*   **Perineal Body Intersection:** It is one of the ten muscles that converge and interlace at the perineal body. The paired superficial transverse perinei muscles meet in the midline at this fibromuscular node alongside the bulbospongiosus, deep transverse perinei, external anal sphincter, and levator ani muscles.
*   **Vascular Supply:** It is supplied by branches of the internal pudendal artery, specifically the perineal artery.

#### Clinical Anatomy
*   **Perineal Tears and Episiotomy:** During vaginal childbirth, the perineum expands significantly. The superficial transverse perinei, along with the perineal body, is highly susceptible to stretching and tearing. In an episiotomy (a surgical incision to enlarge the vaginal opening), these muscle fibers might be purposefully incised to prevent uncontrolled, ragged tearing into the anal sphincters.
*   **Pudendal Nerve Block:** Because the muscle is innervated by the perineal branch of the pudendal nerve, a pudendal nerve block (typically administered near the ischial spine or above the ischial tuberosity) will effectively anesthetize this muscle along with the rest of the perineal musculature during obstetric procedures.

#### Memory Aid
To easily remember the three muscles located within the superficial perineal pouch, use the mnemonic **BIS** (think of storing **BIS**cuits in your pouch!):
*   **B**ulbospongiosus
*   **I**schiocavernosus
*   **S**uperficial transverse perinei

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
