---
status: pending
tags: []
subject: Obstetrics
topic: Safe Motherhood, Epidemiology And Obstetrics In Developing Countries
up: 283
---

# maternal Morbidity

### Definition and Scope of Maternal Morbidity

Obstetric morbidity or maternal morbidity originates from any cause related to pregnancy or its management at any time during the antepartum period, intrapartum period, and postpartum period (usually up to 42 days after confinement). While immense global attention is directed toward preventing [[maternal mortality]], assessing and managing maternal morbidity remains equally critical for ensuring the long-term health and well-being of women, particularly in the context of the Safe Motherhood Initiative.

### Epidemiology and Significance

In both developed and developing nations, maternal morbidity serves as a sensitive index of the quality of the [[health care delivery system]]. 

*   **The "Iceberg" Phenomenon:** It has been estimated that for every single maternal death, at least 15 more women suffer from severe morbidities.
*   **Global Impact:** An optimistic estimate suggests that 5–7 million women worldwide suffer a severely impaired quality of life as a result of short-term or long-term disability arising from childbirth complications.
*   **Developing Countries:** The burden of morbidity is exponentially higher in developing countries due to unregulated fertility, unsafe abortion, inadequate [[antenatal care]], and a lack of trained birth attendants.

### Clinical Parameters of Obstetric Morbidity

According to standard obstetric guidelines, a woman is considered to have experienced maternal morbidity if she presents with any of the specific clinical parameters during the gestational period or puerperium.

**Mnemonic to remember the 5 parameters:** **FAB-HR**
*   **F**ever
*   **A**symptomatic bacteriuria
*   **B**lood pressure elevated
*   **H**emoglobin reduced
*   **R**ecurrent bleeding

| Parameter | Diagnostic Criteria |
| :--- | :--- |
| **[[Fever]]** | Temperature more than 100.4°F or 38°C and continuing for more than 24 hours. |
| **[[Blood pressure]]** | Readings of more than 140/90 mm of Hg. |
| **Vaginal bleeding** | Recurrent episodes of vaginal bleeding. |
| **[[Hemoglobin]]** | Hb% less than 10.5 g/dL, irrespective of the gestational period. |
| **Urinary Tract Infection** | Presence of asymptomatic bacteriuria of pregnancy. |

### Severe Maternal Morbidity and the "Near Miss" Concept

Because actual maternal deaths have become relatively uncommon in highly monitored settings, the practice of analyzing **severe maternal morbidity** has evolved as a surrogate to improve obstetrical care and perinatal care. 

*   **Near Miss (Close Call):** This is defined as an unplanned event caused by a system error or clinical complication that does not result in patient injury or death, but had the severe potential to do so.
*   Evaluating near miss cases allows healthcare institutions to implement focused safety efforts and prevent future maternal mortality.

> [!warning] Diagram Alert
> Flowchart depicting the clinical progression from a normal pregnancy, to obstetric complication, to severe maternal morbidity (near miss), and finally to maternal death if appropriate interventions are not administered

#### Categories of Severe Maternal Morbidity
A system implemented to track serious adverse clinical events identifies the following as major indicators of severe maternal morbidity:

*   **Hemorrhagic shock** and need for massive blood transfusions.
*   **[[Eclampsia]]** (seizures complicating pregnancy-induced hypertension).
*   **Emergency peripartum hysterectomy** (usually performed to arrest intractable [[postpartum hemorrhage]]).
*   **Cerebrovascular disorders** (e.g., [[Stroke and Rheumatic Heart Disease|stroke]], intracranial hemorrhage).
*   **Anesthesia complications** (e.g., failed intubation, gastric acid aspiration).
*   **Respiratory complications:** requiring mechanical ventilation, development of [[Hemodynamic Pulmonary Edema|pulmonary edema]], or [[Acute Respiratory Distress Syndrome]] (ARDS).
*   **Cardiovascular events:** [[Heart failure]] or the need for cardiac surgery.
*   **Renal complications:** [[Acute renal failure]].
*   **Hematological events:** [[Clotting Factors|Coagulopathy]] or disseminated intravascular coagulation (DIC).
*   **Infectious complications:** [[Sepsis|Septicemia]] or severe [[puerperal sepsis]].

### Remote and Long-Term Morbidities

If acute obstetric emergencies are survived but not optimally managed, women can suffer from chronic, debilitating conditions collectively termed as obstetric legacy. 

Common remote complications include:
*   **From Unsafe Abortion:** [[Chronic pelvic pain]], [[dyspareunia]], increased risk of [[ectopic pregnancy]], and secondary infertility due to tubal blockage.
*   **From [[Obstructed Labor]]:** Vesicovaginal fistula (VVF), [[rectovaginal fistula]] (RVF), stress urinary incontinence, and pelvic organ prolapse.
*   **From Postpartum Hemorrhage:** Chronic debility, severe [[Definition and Classification of Anemia|anemia]], and Sheehan’s syndrome (selective [[Hypopituitarism]]).
*   **Psychological Morbidity:** Severe emotional depression, postpartum psychosis, and post-traumatic stress disorder following traumatic childbirth experiences.

### Prevention and Safe Motherhood Strategies

To combat both mortality and morbidity, the Safe Motherhood Initiative and the Reproductive and Child Health (RCH) programs emphasize comprehensive interventions:

1.  **Emergency Obstetric Care (EmOC):** Ensuring round-the-clock availability of blood transfusion facilities, anesthetic service, and surgical capabilities for cesarean delivery at [[Levels of Health Care\|First Referral Units]] (FRUs).
2.  **Skilled Attendance:** Achieving 100% deliveries conducted by a skilled birth attendant (SBA) capable of early recognition of morbidities.
3.  **Risk Assessment:** Continuous screening during antenatal care to identify high-risk cases (e.g., severe anemia, [[preeclampsia]]) and refer them to specialized centers appropriately.
4.  **Safe Abortion Services:** Providing medically sound termination facilities to curb the massive morbidity associated with unsafe abortion practices.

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
