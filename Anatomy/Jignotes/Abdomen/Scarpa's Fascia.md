---
status: pending
tags: []
subject: Anatomy
topic: Abdomen
up: 568
---

# Scarpa's Fascia

### Overview
In the lower part of the anterior abdominal wall (below the level of the umbilicus), the [[superficial fascia]] splits into two distinct layers:
*   **Fascia of Camper:** The superficial fatty layer.
*   **Fascia of Scarpa:** The deep membranous layer.

The various contents of the superficial fascia, such as cutaneous nerves, blood vessels, and lymphatics, course between these two fascial layers.

### Anatomical Continuations and Attachments
Scarpa's fascia presents specific attachments and continuations that dictate the physical boundaries for fluid spread in the lower abdomen and pelvic regions:

*   **Superiorly:** Fades out gradually above the umbilicus, where the superficial fascia merges back into a single, unified layer of connective tissue.
*   **Inferiorly (Thigh region):** Attaches firmly to the deep fascia of the thigh (fascia lata) along a horizontal line known as **Holden's line**, which runs just below and parallel to the [[inguinal ligament]].
*   **Inferiorly (Perineal region):** Passes over the pubic symphysis and continues into the perineum as the membranous layer of the superficial perineal fascia, known as **[[Colles' fascia]]**.
*   **External Genitalia:** In the male, both the fatty layer (Camper's) and the membranous layer (Scarpa's) lose their typical characteristics in the penis and scrotum, where they are replaced by the involuntary **Dartos muscle**.

> [!warning] Diagram Alert
> sagittal section of the lower abdomen and pelvis showing the continuity of Scarpa's fascia with Colles' fascia and the dartos tunic, and the attachment to the fascia lata of the thigh (Holden's line)

### Clinical Anatomy: Extravasation of urine
The specific attachments of Scarpa's fascia and its continuation (Colles' fascia) form a clinically significant barrier against the spread of infection, blood, or urine. 

*   **Mechanism:** If the spongy (penile) urethra is ruptured (e.g., from a severe straddle injury), urine can leak out into the superficial perineal pouch.
*   **Path of Spread:** Because of the fascial continuities, the extravasated urine and blood can track:
    1.  Forward into the scrotum (deep to Dartos fascia).
    2.  Upward around the shaft of the penis.
    3.  Superiorly into the lower anterior abdominal wall (deep to Scarpa's fascia).
*   **Restricted Spread:** The fluid **cannot** spread into the following areas due to strict fascial fusion lines:
    *   *Downwards into the thigh*, because Scarpa's fascia attaches firmly to the fascia lata at Holden's line.
    *   *Backwards into the ischioanal fossa*, because Colles' fascia attaches to the posterior margin of the perineal membrane.

### Summary Table: Fascial Layers of the Lower Abdomen

| Feature | Camper's Fascia | Scarpa's Fascia |
| :--- | :--- | :--- |
| **Position** | Superficial | Deep |
| **Tissue Type** | Adipose (fatty) tissue | Membranous connective tissue |
| **Genital continuation** | Blends with Dartos muscle | Blends with Dartos muscle |
| **Perineal continuation** | Superficial perineal fat | Colles' fascia |
| **Thigh continuation** | Continuous with superficial fascia of the thigh | Attaches to fascia lata below the inguinal ligament |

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
