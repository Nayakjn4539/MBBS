---
status: pending
tags: []
subject: Anatomy
topic: Perineum
up: 743
---

# Urogenital Triangle

### Boundaries of the Urogenital triangle
The urogenital triangle is the anterior subdivision of the diamond-shaped perineum, facing inferiorly and anteriorly. 
*   **Anteriorly:** Pubic symphysis.
*   **Anterolaterally:** Ischiopubic rami.
*   **Posteriorly:** An imaginary inter-ischial line (running between the two ischial tuberosities), which usually overlies the posterior border of the superficial transverse perinei muscles. 
*   **Superficial extent:** In males, it encompasses the scrotum and root of the penis. In females, it extends to the labia majora and mons pubis.

> [!warning] Diagram Alert
> boundaries of the urogenital triangle showing the pubic symphysis, ischiopubic rami, and inter-ischial line

### Fascial Layers of the Urogenital Triangle
The fascial arrangement in this region creates distinct compartments critical for understanding the spread of infections or extravasated urine.

#### 1. Superficial Perineal Fascia (Colles' Fascia)
*   **Nature:** The deep membranous layer of the superficial fascia.
*   **Posterior attachment:** Firmly attached to the posterior border of the [[Perineal membrane]].
*   **Lateral attachment:** Margins of the pubic arch and ischiopubic rami.
*   **Anterior continuity:** Continues anteriorly over the scrotum (containing the dartos muscle) and onto the anterior abdominal wall as the membranous layer of superficial fascia (Scarpa's fascia). 
*   *Clinical Importance:* Extravasated urine from a ruptured spongy urethra collects deep to Colles' fascia, spreading into the scrotum and lower abdominal wall, but is prevented from spreading into the thigh or anal triangle due to its firm fascial attachments.

#### 2. Perineal Membrane
*   **Nature:** A thick, triangular fibrous sheet.
*   **Lateral attachment:** Periosteum of the ischiopubic rami.
*   **Apex (Anterior):** Attached to the arcuate pubic ligament (thickened anteriorly to form the transverse perineal ligament).
*   **Posterior border:** Fuses with the deep parts of the perineal body and the fascia of the deep transverse perinei.
*   **Function:** It is a key structural landmark that divides the urogenital triangle into the deep and superficial perineal spaces.

---

### Perineal Spaces (Pouches)

#### Superficial perineal pouch
Located between the superficial perineal fascia (Colles' fascia) inferiorly and the perineal membrane superiorly.

**Contents Comparison:**
| Feature | Male | Female |
| :--- | :--- | :--- |
| **Erectile Tissues** | Root of penis: 2 corpora cavernosa, 1 corpus spongiosum (traversed by urethra) | Crura of clitoris (2 corpora cavernosa), Bulbs of vestibule (split to accommodate vagina/urethra) |
| **Muscles** | Ischiocavernosus, Bulbospongiosus, Superficial transverse perinei | Ischiocavernosus, Bulbospongiosus, Superficial transverse perinei |
| **Glands** | None (Bulbourethral glands are in the deep pouch) | Greater vestibular (Bartholin's) glands |
| **Nerves & Vessels**| Posterior scrotal nerves/vessels, deep and dorsal arteries of penis, artery of bulb | Posterior labial nerves/vessels, deep and dorsal arteries of clitoris, artery of bulb of vestibule |

#### Deep perineal pouch
A thin, open space located above the perineal membrane and below the endopelvic fascia of the pelvic floor. 

**Contents Comparison:**
| Feature | Male | Female |
| :--- | :--- | :--- |
| **Tubes** | Membranous urethra | Urethra and vagina |
| **Sphincteric Muscles** | External urethral sphincter (rhabdosphincter) | External urethral sphincter, Compressor urethrae, Sphincter urethrovaginalis |
| **Transverse Muscles** | Deep transversus perinei | Deep transversus perinei |
| **Glands** | Bulbourethral (Cowper's) glands | None |
| **Nerves & Vessels** | Dorsal nerve of penis, branches of internal pudendal artery (deep/dorsal arteries of penis, artery to bulb) | Dorsal nerve of clitoris, branches of internal pudendal artery (deep/dorsal arteries of clitoris, artery to bulb) |

> [!warning] Diagram Alert
> coronal section of the male and female perineum showing the superficial and deep perineal pouches with their respective contents

---

### The [[Perineal body]] (Central Tendon of Perineum)
A fibromuscular node located in the median plane, approximately 1.25 cm in front of the anal margin, acting as the critical anchor for the pelvic diaphragm and perineum.

**Muscles Interlacing at the Perineal Body:**
A total of **10 muscles** converge and interlace here:
1.  **Unpaired (2 muscles):**
    *   External anal sphincter
    *   Longitudinal muscle coat of the anal canal
2.  **Paired (8 muscles total, 4 on each side):**
    *   Bulbospongiosus
    *   Superficial transversus perinei
    *   Deep transversus perinei
    *   Levator ani (pubococcygeus/pubo-analis part)

*(Note: In females, the sphincter urethrovaginalis also attaches here).*

> **Mnemonic for muscles of the Perineal Body:**
> **"E L B O W S & D E E P L E G S"** (Simplified: **B S E D L**)
> * **B**ulbospongiosus
> * **S**uperficial transverse perinei
> * **E**xternal anal sphincter
> * **D**eep transverse perinei
> * **L**evator ani & **L**ongitudinal coat of anal canal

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
