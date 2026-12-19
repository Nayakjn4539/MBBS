---
status: pending
tags: []
subject: Anatomy
topic: Abdomen
up: 569
---

# Bucks's Fascia

### Buck's Fascia

**Definition and Eponym**
*   **Buck's fascia** is anatomically defined as the penile fascial sheath. 
*   The structure derives its name from **Gordon Buck** (1807–1877), a distinguished surgeon from New York, USA.

**Anatomical Context: Abdominal and Perineal Fascial Continuities**
To understand Buck's fascia, it is essential to trace the continuity of the [[superficial fascia]] from the anterior abdominal wall down into the perineum and penis:
*   The superficial fascia of the anterior abdominal wall extends downwards onto the penis.
*   In the lower abdomen, this fascia splits into a superficial fatty layer (fascia of Camper) and a deep membranous layer (fascia of Scarpa). 
*   As it continues into the penis, the fatty layer becomes completely devoid of fat.
*   The membranous layer (Scarpa's fascia) continues inferiorly into the perineum, where it transitions into a similar membranous layer known as [[Colles' fascia]]. 

| Abdominal Fascia | Perineal/Penile Equivalent | Key Feature |
| :--- | :--- | :--- |
| Fascia of Camper (Superficial fatty) | Dartos fascia (Dartos muscle in scrotum) | Devoid of fat in the penis. |
| Fascia of Scarpa (Deep membranous) | Colles' fascia | Continuous from the abdomen into the perineum. |
| Deep Fascia | Buck's Fascia | Forms the penile fascial sheath. |

*(Note: The following detailed structural relations regarding the exact boundaries and contents of Buck's fascia are not from the provided sources and should be independently verified.)*
*   Buck's fascia forms the deep fascia of the penis.
*   It securely envelops the three erectile bodies of the penis: the two dorsally placed *corpora cavernosa* and the ventrally placed *corpus spongiosum*.
*   It lies deep to the superficial dartos fascia and superficial to the tough *tunica albuginea* that directly surrounds the erectile cylinders.
*   It splits to encompass the deep dorsal vein of the penis, effectively separating it from the superficial dorsal vessels located in the dartos layer.

**Clinical Anatomy**
*   **Extravasation of Urine:** The precise attachments of the fascial layers (Scarpa's fascia of the abdomen and Colles' fascia of the perineum) are highly clinically significant because they dictate the pathway for the extravasation of urine. If the urethra ruptures, these fascial attachments prevent the extravasated urine from passing backwards into the ischioanal fossa or downwards into the thigh.
*   *(Note: Additional clinical information not in the provided sources: If a urethral rupture occurs but Buck's fascia remains intact, the collection of blood and urine is confined to the penile shaft. If Buck's fascia tears, the fluid extravasates into the superficial perineal pouch, spreading to the scrotum and lower anterior abdominal wall deep to Scarpa's fascia).*

**Mnemonic for Abdominal Fascia**
To remember the order of the superficial fascial layers of the abdomen that extend toward the pelvis:
*   **C**amper's is **C**hunky (Fatty/Superficial)
*   **S**carpa's is **S**trong (Membranous/Deep)

> [!warning] Diagram Alert
> cross section of the penis showing the layers of fascia including bucks fascia enveloping the corpora cavernosa and corpus spongiosum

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
