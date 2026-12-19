---
status: pending
tags: []
subject: Obstetrics
topic: Gynecological Disorders In Pregnancy
up: 150
---

# Prolapse of Uterus in Pregnancy

### Uterine Prolapse in Pregnancy

[[Uterine prolapse]] is a condition defined as the descent or herniation of the [[uterus]] into or beyond the [[vagina]]. It occurs due to the weakness of the middle compartment of the pelvic vault. While uncommonly initiated during pregnancy, pre-existing genital prolapse requires careful management throughout gestation, labor, and the postpartum period to prevent maternal morbidity.

#### Clinical Presentation
*   Symptoms of a [[retroverted gravid uterus]] or genital prolapse are typically most pronounced during early pregnancy. 
*   Patients often experience a descending mass, pelvic pressure, backache, and associated [[urinary retention]] or urinary tract infection.

#### Management During Pregnancy

**1. When the Cervix is Outside the Introitus:**
*   **Manual Replacement:** The prolapsed cervix must be gently replaced inside the vagina.
*   **Supportive Therapy:** It is kept in position by inserting a ring pessary.
*   **Duration:** The pessary should be maintained in place until the **18th–20th week of pregnancy**. By this time, the body of the uterus becomes sufficiently enlarged to naturally rest on the brim of the pelvis, thus preventing further descent.

**2. When the Pelvic Floor is Extremely Lax / Mass is Edematous:**
*   **Postural Therapy:** The patient must lie in bed with the foot end elevated by approximately 20 cm.
*   **Topical Treatment:** To relieve local [[edema]] and congestion, the prolapsed mass should be covered with gauze soaked in a mixture of glycerine and acriflavine. 
*   **Follow-up:** This conservative treatment is continued until the 18th–20th week of pregnancy. Once the prolapsed mass reduces in size and remains inside the vagina, the patient is permitted to ambulate.

> [!warning] Diagram Alert
> Flowchart illustrating the trimester-wise management and intervention criteria for uterine prolapse in pregnancy

#### Management During Labor (Intranatal Care)
Close supervision is required during labor as the altered anatomy can complicate cervical dilatation and fetal descent. 
*   **Vaginal Delivery:** Can be anticipated if the cervix dilates normally and the fetal head descends without obstruction.
*   **Operative Delivery:** If the fetal head remains high up, or if the cervix remains edematous, thick, or fails to dilate adequately, a [[cesarean section]] is the safest and recommended procedure.

#### Management During the Puerperium (Postpartum)
The postpartum period is critical as the sudden decrease in intra-abdominal pressure and loss of uterine volume can exacerbate the prolapse.

*Mnemonic for Puerperium Management: **FLAP***
*   **F**lat: The patient should lie strictly flat on the bed.
*   **L**ocal care: If the prolapsed mass remains outside, it must be protected and covered with gauze soaked in glycerine and acriflavine.
*   **A**ntibiotics: Administer a prophylactic antibiotic to prevent ascending infections.
*   **P**essary: If [[subinvolution]] (delayed return of the uterus to its non-pregnant size) is evident, a ring pessary may be inserted until uterine involution is successfully completed.

#### Complications During Puerperium
If poorly managed, a prolapsed uterus can lead to significant postpartum morbidities:
1.  **Subinvolution**: Failure of the uterus to adequately shrink.
2.  **Uterine sepsis**: High risk of infection due to exposed mucosal surfaces and altered natural barriers.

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
