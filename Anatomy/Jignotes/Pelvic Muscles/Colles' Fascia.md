---
status: pending
tags: []
subject: Anatomy
topic: Pelvic Muscles
up: 699
---

# Colles' Fascia

### Definition and Overview
**Colles' fascia** is the deep membranous layer of the superficial fascia of the perineum. It is a critical anatomical structure in the urogenital region, particularly due to its specific attachments and its role in forming fascial spaces that dictate the spread of infection or fluid. 

### Anatomical Continuities
*   **Anteriorly:** It is continuous with the membranous layer of the superficial fascia of the anterior abdominal wall, known as [[Scarpa's fascia]].
*   **In the Scrotum:** The membranous fascia is replaced by or continuous with the dartos muscle and its associated fascia.

### Attachments
The specific bony and fascial attachments of Colles' fascia create a sealed compartment in certain directions while remaining open in others. 

| Direction | Attachment / Continuity |
| :--- | :--- |
| **Anterior** | Open and continuous with Scarpa's fascia of the anterior abdominal wall. |
| **Posterior** | Firmly attached to the posterior border of the [[perineal membrane]]. |
| **Lateral** | Firmly attached to the ischiopubic rami (pubic arch) on each side. |

### Formation of the Superficial Perineal Pouch
Colles' fascia forms the superficial (inferior) boundary of the [[superficial perineal pouch]] (a space in the urogenital triangle). 

| Boundary | Structure |
| :--- | :--- |
| **Superficial (Floor)** | Colles' fascia |
| **Deep (Roof)** | Perineal membrane |
| **Posteriorly** | Closed by the fusion of the perineal membrane with Colles' fascia |
| **Anteriorly** | Open and continuous with the spaces of the scrotum, penis, and anterior abdominal wall |

> [!warning] Diagram Alert
> sagittal section of the male pelvis and perineum showing the continuous layer of scarpa's fascia and colles' fascia, highlighting the boundaries of the superficial perineal pouch

### Clinical Anatomy: Extravasation of Urine
The anatomical attachments of Colles' fascia are highly significant in cases of a ruptured spongy urethra (often due to straddle injuries).

*   **Permitted Spread:** Because Colles' fascia is open anteriorly, extravasated urine and blood will track forwards into the scrotum, around the penis, and superiorly into the lower anterior abdominal wall (deep to Scarpa's fascia). 
*   **Prevented Spread:** The firm attachments of Colles' fascia *prevent* the fluid from spreading:
    1.  **Backwards:** Into the ischioanal/ischiorectal fossa (due to fusion with the posterior border of the perineal membrane).
    2.  **Downwards:** Into the thigh (due to firm attachments to the ischiopubic rami and the fascia lata of the thigh).

> **Mnemonic:** 
> To remember where urine *can* go when the bulbar urethra ruptures, remember **SAP**:
> *   **S**crotum
> *   **A**bdomen (anterior wall)
> *   **P**enis
> *(It is "sapped" from going to the Thighs or Anal triangle!)*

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
