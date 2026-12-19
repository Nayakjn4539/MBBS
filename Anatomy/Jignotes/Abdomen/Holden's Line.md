---
status: pending
tags: []
subject: Anatomy
topic: Abdomen
up: 570
---

# Holden's Line

**Definition and Anatomical Location**
Holden's line is an important anatomical and clinical landmark situated at the junction of the lower anterior abdominal wall and the upper thigh. 
*   **Formation:** It represents the firm line of attachment of the membranous layer of the superficial fascia of the abdomen ([[Scarpa's fascia]]) to the deep fascia of the thigh (fascia lata).
*   **Origin Point:** The line begins a little lateral to the pubic tubercle and extends laterally across the upper thigh.

**Fascial Continuities**
Understanding Holden's line requires a clear picture of the continuous fascial planes of the abdomen and perineum:
1.  **Abdomen:** The superficial fascia divides into a superficial fatty layer (Camper's fascia) and a deep membranous layer (Scarpa's fascia).
2.  **Perineum:** Scarpa's fascia continues inferiorly into the perineal region, where it changes its name to [[Colles' fascia]].
3.  **Thigh:** Instead of continuing down the lower limb, Scarpa's fascia firmly fuses with the fascia lata (deep fascia) of the thigh precisely at Holden's line.

**Clinical Significance: Extravasation of Urine**
The absolute primary clinical relevance of Holden's line is seen during a **rupture of the urethra** (specifically, the spongy or penile urethra). 

*   **Pathway of Extravasation:** When the urethra ruptures, urine escapes into the superficial perineal space. From there, it tracks along the path of least resistance beneath the membranous fascial layers.
*   **The Barrier Effect:** Because Scarpa's fascia binds tightly to the fascia lata at Holden's line, this attachment acts as an impenetrable barrier. The extravasated urine is physically blocked from descending downwards into the thigh.
*   **Resulting Accumulation:** Blocked from entering the thigh by Holden's line, and blocked from passing backward into the ischiorectal fossa by the attachments of Colles' fascia, the urine is forced to ascend upwards into the anterior abdominal wall.

> [!warning] Diagram Alert
> Sagittal and anterior views showing the continuous fascial planes of the abdomen and perineum, specifically highlighting Holden's line as a barrier preventing extravasated urine from descending into the thigh.

**Summary of Fascial Boundaries and Urine Extravasation**

| Anatomical Region | Fascial Layer | Boundary/Attachment Function | Clinical Result During Urethral Rupture |
| :--- | :--- | :--- | :--- |
| **Anterior Abdominal Wall** | Scarpa's fascia | Loose attachment to underlying abdominal muscles | Allows urine to ascend and accumulate in the lower abdomen. |
| **Upper Thigh** | Holden's Line (Scarpa's fused to Fascia Lata) | Firm horizontal linear attachment lateral to the pubic tubercle | **Prevents** urine from descending into the anterior thigh. |
| **Perineum** | Colles' fascia | Attached to the posterior margin of the perineal membrane | **Prevents** urine from passing backwards into the ischiorectal fossa. |

***Mnemonic to remember urine extravasation limits:***
*Urine can **S**oar up to **S**carpa's, but **H**olden's **H**olds it from the thigh, and **C**olles' **C**ontains it from the back!*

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
