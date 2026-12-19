---
status: pending
tags: []
subject: Obstetrics
topic: Normal Puerperium
up: 90
---

# Involution of the Uterus

**Definition**
Uterine involution is the normal physiological process during the puerperium whereby the [[uterus]] undergoes a gradual reduction in size, reversing the hypertrophic changes of pregnancy and returning to its normal, non-pregnant state. 

**Mechanism of Involution**
The structural remodeling by which the uterus shrinks back is strictly regulated by anatomical and physiological changes:
*   **Cellular Level:** The massive reduction in uterine size is primarily achieved by a marked decrease in the *size* of the individual muscle cells (myometrial cells), rather than a reduction in their total number.
*   **Structural Changes:** The lower uterine segment contracts actively, shortens, and gradually remodels to become the uterine isthmus.
*   **Vascular Changes:** The large, engorged [[blood vessels]] at the placental site undergo occlusion through [[thrombosis]] and subsequent hyalinization.

> [!warning] Diagram Alert
> diagram showing the shrinking size of the myometrial cells compared to their hypertrophied state during pregnancy

**Clinical Assessment of Fundal Height**
Monitoring the descent of the uterine fundus is a critical clinical parameter assessed daily during the postnatal period to ensure normal recovery. 
*   **Immediately following delivery:** Upon the expulsion of the placenta and fetal membranes, the uterus feels hard and well-contracted, often clinically described as having a "cricket ball" consistency. At this point, the fundus is palpable exactly at the level of the umbilicus.
*   **Daily Progression:** The fundal height progressively decreases by approximately 1 cm (about one fingerbreadth) every day.
*   **At 1 week (7 days):** The fundus lies approximately midway between the umbilicus and the pubic symphysis.
*   **At 2 weeks (14 days):** The uterus descends fully into the pelvic cavity and is no longer palpable on abdominal examination.
*   **At 6 weeks:** The uterus completely returns to its pre-pregnant anatomical size and position.

> [!warning] Diagram Alert
> illustration of the maternal abdomen showing the stepwise descent of the uterine fundus from day zero to day fourteen postpartum

*Mnemonic for Fundal Height Descent:*
*Remember the rule of* **U-1-2-6** *for Involution:*
*   **U**mbilicus – Level at day 0 (delivery)
*   **1** cm – Decrease per day
*   **2** weeks – Unpalpable (becomes a pelvic organ again)
*   **6** weeks – Returns to completely normal pre-pregnant size

**Weight Changes of the Uterus**
The physical mass of the uterus dramatically decreases alongside its overall volume over the 6-week span.

| Time Postpartum | Approximate Uterine Weight |
| :--- | :--- |
| Immediately post-delivery | 1000 g |
| 1 week | 500 g |
| 2 weeks | 300 g |
| 6 weeks | 100 g |

*Mnemonic for Uterine Weight:*
*Think of* **10-5-3-1** *(multiply by 100 grams):*
*   **10**00g at birth
*   **5**00g at 1 week
*   **3**00g at 2 weeks
*   **1**00g at 6 weeks

**Monitoring and Associated Clinical Events**
*   **Composite Charting:** A daily progress chart must be maintained noting the height of the uterus above the symphysis pubis (measured at a fixed time after evacuating the [[urinary bladder]] and bowel), along with the character of the [[lochia]] to ensure involution is tracking normally.
*   **After pains:** Spasmodic, painful uterine contractions frequently occur in the early puerperium as the uterus vigorously involutes. The release of endogenous [[oxytocin]] facilitates this process, promoting milk ejection as well as the contractions needed for involution.
*   **[[Subinvolution]]:** If the normal anatomical reduction of the uterus is delayed or impaired (evident by an arrested descent of the fundus, persistent abnormal lochia, or a boggy feel), it is termed subinvolution.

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
