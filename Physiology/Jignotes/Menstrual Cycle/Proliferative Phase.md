---
status: pending
tags: []
subject: Physiology
topic: Menstrual Cycle
up: 1035
---

# Proliferative Phase

### Proliferative Phase of the Menstrual Cycle

The proliferative phase (also known as the preovulatory phase) typically occurs from the 6th to the 14th day of a standard 28-day menstrual cycle. The exact length of this phase is highly variable among women and dictates the overall length of the cycle. This phase is entirely driven by the secretion of [[estrogen]] from the developing ovarian follicle. 

#### Uterine (Endometrial) Changes
Following the menstrual phase, only the deep 1/3 of the endometrium, known as the stratum basale, is left intact without shedding. During the proliferative phase, the following structural restorations occur:
*   **Cellular Proliferation:** High levels of estrogen stimulate rapid multiplication of the endometrial cells. 
*   **Glandular and Vascular Growth:** There is significant proliferation and lengthening of the uterine glands and the regrowth of spiral arteries (blood vessels) to supply the expanding tissue.
*   **Thickness:** By the end of this phase, the endometrial thickness increases substantially, reaching approximately 5 mm. 

> [!warning] Diagram Alert
> structural changes of the endometrium thickening alongside the rising estrogen levels and the developing ovarian follicle

#### Cervical and Vaginal Changes
Under the influence of rising estrogen during the preovulatory period, distinct changes occur to facilitate sperm survival and transport:
*   **Cervical Mucus:** The mucus becomes thin, elastic, and alkaline. 
    *   ***[[Spinnbarkeit]]:*** The mucus becomes highly stretchable and can be pulled into long threads.
    *   ***[[Fern Test]]:*** When the cervical mucus is spread on a slide and allowed to dry, it forms a distinct fern-like pattern under a microscope. This indicates high estrogenic activity.
*   **Vaginal Epithelium:** The epithelial lining becomes thick and cornified by the 14th day. 

#### Breast Changes
The mammary glands also respond to the hormonal fluctuations of this phase. Estrogen specifically causes **ductal proliferation** (proliferation of the mammary ducts) in the breasts.

#### Hormonal Milieu and the End of the Phase
1.  **Follicular Growth:** [[Follicle-Stimulating Hormone|FSH]] stimulates the growth of the antral follicle, which in turn secretes increasing amounts of estrogen.
2.  **Positive Feedback:** Between the 11th and 13th day of the cycle, the persistently high levels of estrogen exert a positive feedback effect on [[Gonadotropin-Releasing Hormone|GnRH]] and anterior pituitary hormones.
3.  **[[LH Surge]]:** This positive feedback triggers a massive release of [[luteinizing hormone]] (LH), known as the LH surge, which occurs around the 12th to 14th day.
4.  **[[Ovulation]]:** The LH surge directly causes the rupture of the [[Graafian follicle]] and the release of the ovum (ovulation) on the 13th to 15th day, marking the definitive end of the proliferative phase.

#### Summary of Target Organ Changes

| Organ | Primary Changes Observed |
| :--- | :--- |
| **[[Uterus]]** | Stratum basale proliferates; uterine glands and blood vessels regrow; endometrial thickness reaches ~5 mm. |
| **Cervix** | Cervical mucus becomes thin, watery, alkaline, and highly stretchable (Spinnbarkeit); exhibits positive fern test. |
| **[[Vagina]]** | Vaginal epithelium becomes thick and cornified. |
| **Breast** | Proliferation of mammary ducts occurs. |

***

**Mnemonic to remember the effects of Estrogen in the Proliferative Phase:**
**"ESTROGEN makes things GROW and FLOW"**
*   **G**lands in the endometrium *grow* longer.
*   **R**ebuilds the stratum basale.
*   **O**vulation is triggered at the end (via LH surge).
*   **W**atery, thin cervical mucus begins to *flow* (allows sperm to swim).

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
