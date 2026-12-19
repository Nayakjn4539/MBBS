---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb
up: 763
---

# Holden's Line 1

### Holden's Line

**Definition and Formation**
Holden's line is a prominent anatomical and clinical boundary located in the upper region of the lower limb. It represents the firm, linear horizontal attachment where the deep membranous layer of the superficial fascia of the anterior abdominal wall, known as [[Scarpa's fascia]], firmly blends with the deep fascia of the thigh ([[fascia lata]]). 

**Anatomical Location and Extent**
*Please note: While the provided sources establish that Holden's line begins a little lateral to the pubic tubercle, the exact measurements and full lateral extent detailed below are drawn from standard anatomical knowledge outside of the given sources. You may want to independently verify this specific external information.*
*   **Medial Attachment:** It begins a little lateral to the pubic tubercle.
*   **Course:** It extends laterally across the upper thigh for approximately 8 cm, fading out laterally.
*   **Position:** It runs nearly parallel to, and slightly below, the fold of the groin (inguinal ligament).

**Clinical Significance: Containment of Extravasated Urine**
The absolute most critical clinical relevance of Holden's line is its role as an impenetrable barrier directing the flow of fluid during a urethral rupture.
*   When a patient suffers a rupture of the anterior urethra (typically from a straddle injury), urine leaks out of the urethra into the surrounding fascial spaces.
*   The membranous layer of the superficial fascia of the abdomen (Scarpa's fascia) is continuous below with the membranous layer of the superficial fascia of the perineum (Colles' fascia).
*   **The Barrier:** The firm attachment of these continuous fascial layers to the fascia lata along Holden's line effectively creates a watertight seal. 
*   **Prevention of Spread:** This tight attachment prevents the passage of extravasated urine downwards into the tissues of the thigh.
*   **Path of Accumulation:** Because the fluid cannot pass down into the thigh (blocked by Holden's line) or backward into the ischiorectal fossa (blocked by the posterior attachments of Colles' fascia), the urine is forced to accumulate in the perineum, swell the scrotum and penis, and ascend upwards into the anterior abdominal wall.

**Summary of Fascial Continuities and Attachments**

| Fascial Layer | Location | Continuity / Attachment |
| :--- | :--- | :--- |
| **Fascia of Camper** | Anterior abdominal wall | Superficial fatty layer; continuous with the superficial fat over the rest of the body. |
| **Scarpa's Fascia** | Anterior abdominal wall | Deep membranous layer; continuous inferiorly with Colles' fascia. |
| **Colles' Fascia** | Perineum | Deep membranous layer of the perineum; attaches to the ischiopubic rami and posterior perineal membrane. |
| **Holden's Line** | Upper thigh | The line of fusion between Scarpa's fascia and the fascia lata of the thigh. |

> [!warning] Diagram Alert
> Line drawing showing the anterior abdominal wall, perineum, and upper thigh with Holden's line marked, indicating the potential fascial spaces for extravasated urine spread and demonstrating how Holden's line completely blocks the downward flow of urine into the anterior thigh

**Mnemonic**
To easily remember the function of this structure during a urethral rupture, think of **HOLD**-en's line: It tightly **HOLDS** the urine back from going down into the legs!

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
