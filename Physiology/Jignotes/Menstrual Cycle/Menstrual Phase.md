---
status: pending
tags: []
subject: Physiology
topic: Menstrual Cycle
up: 1034
---

### The Menstrual Phase

The **menstrual phase** is the first phase of the menstrual cycle, characterized by the regular shedding of the inner lining of the uterus. 

#### Duration and Volume
*   **Duration:** Normally lasts for 1 to 5 days, though flows as short as 1 day and as long as 8 days can occur in normal women. 
*   **Volume:** The average blood loss is about 30 mL. Normal ranges vary from slight spotting to 80 mL. Blood loss exceeding 80 mL is considered abnormal.

#### Hormonal Basis and Endometrial Changes
The shedding of the uterine lining is strictly regulated by the fluctuation of ovarian hormones:
*   **Hormonal Withdrawal:** If [[fertilization]] does not occur, the [[corpus luteum]] regresses into the [[corpus albicans]]. This leads to a sudden drop (withdrawal) in the circulating levels of [[estrogen]] and [[progesterone]].
*   **Vascular Changes:** The sudden withdrawal of hormones causes intense vasoconstriction and coiling of the spiral arteries supplying the endometrium.
*   **Tissue Ischemia and Shedding:** The severe vasoconstriction leads to ischemia and necrosis of the endometrial tissue. Consequently, the superficial 2/3rd of the endometrium (the stratum functionale) is shed. 
*   **Retention for Regeneration:** The deep 1/3rd of the endometrium (the stratum basale) is supplied by the basilar artery and is left intact without shedding. It serves as the regenerative layer for the next cycle.

> [!warning] Diagram Alert
> structural changes in the layers of the endometrium and fluctuating hormone levels during the menstrual phase

#### Composition of Menstrual Blood
Menstrual blood is unique in its composition and typically does not clot unless the flow is excessively heavy. 

| Component Category | Description and Details |
| :--- | :--- |
| **Blood Supply** | Predominantly arterial blood (75%), with venous blood comprising only 25% of the flow. |
| **Tissue Components** | Contains necrotic tissue debris, mucus, and serous fluid from the sloughed stratum functionale. |
| **Enzymes** | High concentration of fibrinolysin released from the endometrial tissue. This enzyme lyses clots, preventing menstrual blood from coagulating under normal conditions. |
| **Hormones/Lipids** | Contains relatively large amounts of [[prostaglandins]], which stimulate uterine muscle contractions to expel the debris. |

*Mnemonic to remember the composition of Menstrual fluid:* **F.A.C.T.S.**
*   **F**ibrinolysin (prevents clots)
*   **A**rterial blood mostly (75%)
*   **C**ellular / **C**ervical mucus
*   **T**issue debris
*   **S**ecretions (Serous fluid & prostaglandins)

#### Applied Physiology and Menstrual Disorders
Variations in the menstrual phase are common indicators of underlying gynecological or endocrine pathology.

*   **[[Dysmenorrhea]]:** Painful menstruation caused by an excessive accumulation of prostaglandins in the [[uterus]], which leads to severe uterine contractions and vasoconstriction.
*   **Menorrhagia:** Abnormally heavy menstrual bleeding (blood loss > 80 mL). 
*   **Hypomenorrhea:** Decreased or unusually light menstrual bleeding.
*   **[[Oligomenorrhea]]:** Irregular and decreased frequency of the menstrual cycle (typically 5-9 cycles per year).
*   **[[Amenorrhea]]:** Complete absence of the menstrual cycle. This can be primary (menstruation has never occurred by puberty) or secondary (cessation of cycle in a woman who previously had normal cycles, such as during pregnancy or [[Physiology of Lactation|lactation]]).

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
