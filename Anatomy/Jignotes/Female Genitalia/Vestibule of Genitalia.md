---
status: pending
tags: []
subject: Anatomy
topic: Female Genitalia
up: 738
---

# Vestibule of Genitalia

### Boundaries and Extent
The vestibule of the vagina is the shallow cavity or space situated between the two Labia minora. 
*   **Anteriorly:** It is bounded by the clitoris and the frenulum of the clitoris.
*   **Posteriorly:** It is bounded by the frenulum of the labia minora (also known as the fourchette) and the posterior commissure.
*   **Laterally:** It is limited by the medial surfaces of the labia minora.

### Openings within the Vestibule
The vestibule acts as a common anatomical chamber for both the urinary and genital tracts. It contains several important openings:

1.  **External Urethral Orifice:** Located in the midline, approximately 2.5 cm posterior to the clitoris and just anterior to the vaginal orifice. It typically appears as a short sagittal cleft with slightly raised margins.
2.  **Vaginal orifice (Introitus):** Situated in the posterior part of the vestibule. In virgins, this opening is partially closed by a thin mucosal fold called the [[Hymen]]. Following its rupture, the remnants of the hymen form rounded elevations known as *carunculae hymenales*.
3.  **Openings of the Para-urethral Glands (Skene's Glands):** These minute ducts open on either side of the lateral margins of the external urethral orifice. 
4.  **Openings of the Greater vestibular glands (Bartholin's Glands):** These two glands each have a 2 cm long duct that opens into the posterolateral vestibule. The orifices are located in the groove between the hymen and the labium minus, corresponding to the 5 and 7 o'clock positions.
5.  **Openings of the Lesser Vestibular Glands:** Numerous microscopic mucous-secreting glands open diffusely across the vestibular surface to keep it moist.

### Structures Associated with the Vestibule
*   **Bulbs of the Vestibule:** Two elongated, oval masses of erectile tissue flanking the vaginal and urethral orifices. They lie superficial to the perineal membrane and are covered by the bulbospongiosus muscle. Their tapering anterior ends unite in front of the urethra via a venous plexus called the *bulbar commissure*, and their expanded posterior ends overlap the greater vestibular glands.
*   **Vestibular Fossa (Fossa Navicularis):** A shallow depression located in the posterior aspect of the vestibule, specifically situated between the vaginal orifice and the frenulum of the labia minora.

### Summary of Vestibular Openings

| Structure / Opening | Anatomical Location | Function / Clinical Relevance |
| :--- | :--- | :--- |
| **External Urethral Orifice** | ~2.5 cm behind the clitoris, anterior to the vagina | Passage of urine; highly distensible |
| **Vaginal Orifice** | Posterior aspect of the vestibule | Birth canal, menstrual fluid passage |
| **Ducts of Greater Vestibular Glands** | Between hymen and labia minora (5 & 7 o'clock) | Secretes clear/whitish mucus for lubrication |
| **Ducts of Para-urethral Glands** | Lateral margins of the urethral orifice | Mucus secretion; homologous to the male prostate |

### Clinical Anatomy
*   **Bartholin's Cyst/Abscess:** Obstruction of the duct of the greater vestibular gland can lead to retention of secretions, forming a cyst. If infected, it becomes a painful abscess in the lower lateral aspect of the vestibule.
*   **Imperforate Hymen:** A congenital condition where the hymen completely seals the vaginal orifice, often presenting at puberty with primary amenorrhea and hematocolpos (accumulation of menstrual blood).
*   **Vestibular Lacerations & Episiotomy:** During childbirth, the vaginal orifice and the posterior vestibule undergo immense stretching. An episiotomy (a deliberate posterolateral incision) is often performed to enlarge the opening and prevent jagged tears involving the perineal body and anal sphincters.

### Mnemonic
To easily recall the order of midline structures in the vestibule from **Anterior to Posterior**:
**C**ats **U**sually **V**acate **F**ast
*   **C**litoris
*   **U**rethral orifice
*   **V**aginal orifice
*   **F**ourchette (Frenulum of labia minora)

> [!warning] Diagram Alert
> inferior view of the female external genitalia showing the boundaries and openings of the vestibule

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
