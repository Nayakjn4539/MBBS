---
status: pending
tags: []
subject: Gynaecology
topic: Displacement Of Uterus
up: 188
---

# Anteflexion of Uterus

### Definition and Normal Anatomy

In the normal anatomical position, the [[uterus]] is maintained in a specific orientation relative to the [[vagina]] and the cervix.

*   **Normal Position:** The uterus is normally **Anteverted** and **Anteflexed**.
*   **Angle of Anteversion:** This is the angle formed between the long axis of the cervix and the long axis of the vagina. It measures approximately **90°**. This forward tilting prevents the uterus from prolapsing through the vagina.
*   **Angle of Anteflexion:** This is the angle between the long axis of the uterine body and the long axis of the cervix. It creates a forward bending of the uterus at the level of the internal os. This angle typically measures **120° to 125°** (obtuse angle).

> [!warning] Diagram Alert
> sagittal section of female pelvis showing the angles of anteversion (90 degrees) and anteflexion (120-125 degrees)

### Pathological Anteflexion

While anteflexion is the normal state, the term is clinically used to describe **exaggerated** or **excessive anteflexion** where the angle between the uterine body and cervix becomes acute (less than 90°). This is often associated with a developmental defect.

#### Etiology

1.  **Congenital (Developmental):**
    *   **Cochleate Uterus:** A C-shaped uterus resulting from the failure of the anterior uterine wall to develop as fast as the posterior wall. The uterus is small, hypoplastic, and sharply bent forward.
    *   **Hypoplasia:** Associated with an infantile uterus.
2.  **Acquired:**
    *   **Adhesions:** Post-inflammatory or post-surgical adhesions affecting the anterior surface of the uterus.
    *   **Tumors:** A uterine fibroid (myoma) on the anterior wall may mimic or accentuate anteflexion.
    *   **Surgical:** Following operations like **ventrosuspension** (surgery to correct retroversion).

### Clinical Features

Pathological anteflexion is rare compared to retroversion or [[uterine prolapse]]. Symptoms are often due to the associated uterine hypoplasia rather than the mechanical bend itself.

#### Symptoms
*   **Asymptomatic:** Many cases are incidental findings.
*   **Dysmenorrhea (Painful Menstruation):**
    *   Usually **spasmodic dysmenorrhea**.
    *   **Mechanism:** The acute angulation at the internal os may obstruct the menstrual flow, causing the uterus to contract vigorously to expel the blood. Alternatively, the pain is associated with the underlying uterine hypoplasia and ischemia.
*   **Infertility:**
    *   Often due to the associated hypoplasia (underdeveloped uterus) or ovarian dysfunction rather than the physical bend.
    *   The acute angle may theoretically hinder sperm transport.
*   **Urinary Symptoms:**
    *   **Frequency/Irritability:** The fundus of the uterus presses directly against the [[urinary bladder]], reducing its capacity or causing irritation.

#### Signs (Diagnosis)
*   **Bimanual Examination:**
    *   The cervix often points downwards and forwards (in the axis of the vagina).
    *   The uterine body is felt distinctively through the **anterior fornix**.
    *   A distinct groove or angle is palpable between the cervix and the body anteriorly.
    *   The uterus is often small (hypoplastic).
*   **Ultrasound:** Confirms the acute angulation and excludes anterior wall fibroids which may mimic anteflexion.

### Differential Diagnosis

It is crucial to distinguish a truly anteflexed uterus from other masses palpable through the anterior fornix:
1.  **Myoma:** An anterior wall subserosal fibroid or intramural fibroid.
2.  **Ovarian Cyst:** A cyst lying in the uterovesical pouch.
3.  **Distended Bladder:** Always ensure the bladder is empty before examination.

### Management

Treatment is rarely required for the displacement itself. Management targets the symptoms.

1.  **Asymptomatic:** No treatment required. Reassurance.
2.  **Dysmenorrhea:**
    *   **Medical:** NSAIDS (Non-steroidal anti-inflammatory drugs) or [[Combined Oral Contraceptives]].
    *   **Surgical (Rare):** Cervical dilatation (D&C) may provide temporary relief by stretching the internal os, but the condition often recurs.
3.  **Infertility:**
    *   Investigation and treatment of the underlying cause (e.g., hormonal therapy for hypoplasia).
    *   Assisted reproductive techniques if necessary.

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
