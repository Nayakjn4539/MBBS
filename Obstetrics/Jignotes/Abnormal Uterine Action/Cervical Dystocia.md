---
status: pending
tags: []
subject: Obstetrics
topic: Abnormal Uterine Action
up: 174
---

# Cervical Dystocia

Cervical dystocia represents a distinct clinical entity within the spectrum of abnormal uterine action, characterized by the failure of the cervix to dilate appropriately during the active phase of parturition. This condition prevents the normal progress of labor and requires prompt identification and management.

#### **Etiology and Classification**
The failure of cervical dilatation can be broadly categorized into organic (structural) and functional abnormalities.

**1. Organic (Mechanical) Causes**
Organic dystocia primarily arises from cervical stenosis, which creates a rigid, non-yielding fibrous cervix. 
*   **Acquired / Iatrogenic**: Most commonly occurs due to fibrosis and scarring from previous gynecological surgeries or treatments. 
    *   *Mnemonic to remember acquired causes*: **CART**
        *   **C** - Cervical conization
        *   **A** - Amputation of the cervix
        *   **R** - [[Radiation therapy]]
        *   **T** - Trachelectomy
*   **Congenital**: Rarely, anatomical anomalies present from birth can result in a stenotic cervix that fails to yield during labor.

**2. Functional Causes (Spastic Lower Segment)**
Disordered uterine action, where the normal polarity of uterine contractions is reversed or uncoordinated, can manifest with severe cervical resistance. 
*   The natural pacemakers do not function in a coordinated rhythm.
*   The contractions of the lower uterine segment become abnormally strong, overpowering fundal dominance.
*   Inadequate relaxation occurs between contractions, leading to a raised basal tone above the critical level of 20 mm Hg.

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of cervical dystocia dividing into organic (structural scarring) vs functional (spastic lower segment) etiologies

#### **Clinical Presentation and Diagnosis**
The diagnosis is typically established during labor when the expected rate of cervical dilation is arrested despite the presence of painful contractions.

| Clinical Feature Category | Specific Findings |
| :--- | :--- |
| **Maternal Symptoms** | Patient experiences extreme agony with unbearable pain often referred to the back. <br> Premature attempts and urges to bear down. <br> Systemic signs of dehydration and ketoacidosis may develop. |
| **Pelvic / Internal Examination** | Inappropriate or arrested dilatation of the cervix. <br> The cervix feels thick and edematous, hanging loosely "like a curtain". <br> The cervix is poorly applied to the presenting part. <br> Fetal membranes are often absent. |
| **Fetal Status** | Fetal distress frequently appears early in the course of labor due to hypertonic contractions. <br> Presence of meconium-stained liquor amnii. <br> It becomes difficult to palpate fetal parts abdominally due to uterine tenderness and high basal tone. |

#### **Management**
*   The definitive treatment of mechanical cervical dystocia caused by an unyielding, stenotic cervix is manual or mechanical cervical dilatation to overcome the fibrous resistance and allow labor to progress.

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
