---
status: pending
tags: []
subject: Gynaecology
topic: Displacement Of Uterus
up: 187
---

# Anteversion of Uterus

**Anteversion** refers to the normal physiological positioning of the [[uterus]] within the pelvic cavity. It describes the forward tilting of the entire uterus (both corpus and cervix) relative to the [[vagina]].

#### **Definition and Angles**

*   **Definition:** Anteversion is the angulation between the long axis of the **cervix** and the long axis of the **vagina**.
*   **Normal Angle:** typically measures **90°** (Forward tilt).
*   **Orientation:** The uterus is tilted forward, resting over the empty [[urinary bladder]].
*   **Distinction from Anteflexion:**
    *   **Anteversion:** Angle between Cervix and Vagina (90°).
    *   **Anteflexion:** Angle between the axis of the uterine body and the axis of the cervix (Typically **120°–125°**).

> [!warning] Diagram Alert
> Sagittal section of female pelvis showing the angles of Anteversion (90 degrees between vagina and cervix) and Anteflexion (120 degrees between cervix and uterine body).

#### **Supports Maintaining Anteversion**

The anteverted position is maintained by the coordinated tension of specific ligaments and the intra-abdominal pressure dynamics.

1.  **Round Ligament of Uterus:**
    *   These ligaments pull the uterine fundus anteriorly.
    *   Acting like guy-ropes, they prevent the uterus from falling backward (retroversion).
2.  **Uterosacral Ligament:**
    *   These pull the cervix posteriorly and upwards.
    *   By pulling the cervix back, they indirectly help tilt the fundus forward (a lever-like action).
3.  **Intra-abdominal Pressure:**
    *   In an anteverted uterus, intra-abdominal pressure acts on the posterior surface of the uterus, pressing it against the bladder.
    *   This prevents the uterus from being pushed down the vaginal canal (prevents pelvic organ prolapse).

#### **Clinical Assessment: Bimanual Examination**

Diagnosis of the uterine position is primarily done via **bimanual pelvic examination**.

*   **Cervical Position:**
    *   In an anteverted uterus, the **cervix points backwards (posteriorly)** towards the hollow of the sacrum.
    *   If the cervix points anteriorly (towards the pubic symphysis), it usually indicates a **retroverted uterus**.
    *   If the cervix is central, the uterus is in **midposition**.
*   **Palpation of Body:**
    *   The examiner can feel the body of the uterus through the anterior vaginal fornix with the internal fingers.
    *   The external (abdominal) hand can palpate the fundus between the symphysis pubis and the umbilicus.
    *   Movement of the cervix by the vaginal fingers transmits movement to the abdominal hand, confirming the continuity of the uterus.

**Table: Clinical Findings in Uterine Positions**

| Feature | **Anteverted Uterus** | **Retroverted Uterus** | **Midposition** |
| :--- | :--- | :--- | :--- |
| **Direction of Cervix** | Points **Posteriorly** (Backwards) | Points **Anteriorly** (Forwards) | Points **Centrally** |
| **Palpability of Fundus** | Palpable per abdomen | Not easily palpable per abdomen | Variable |
| **Access for Sounding** | Uterine sound guided anteriorly | Uterine sound guided posteriorly | Straight |

#### **Clinical Significance**

1.  **Protection against Prolapse:**
    *   The anteverted position is the primary defense against **[[uterine prolapse]]**.
    *   When the uterus is anteverted, the axis of the uterus is almost perpendicular to the axis of the vagina.
    *   Increases in intra-abdominal pressure (coughing, straining) push the uterus against the **levator ani** muscle plate and the bladder, rather than pushing it down the vaginal canal.
2.  **Fertility:**
    *   The posterior pointing cervix in an anteverted uterus dips into the seminal pool in the **posterior fornix** of the vagina, facilitating sperm entry.
3.  **Instrumentation:**
    *   During procedures like D&C or IUCD insertion, the curvature of the instruments (e.g., **uterine sound**) must match the anteverted curve to avoid perforation.

#### **Pathological Variations**

While anteversion is normal, extreme deviations or restrictions in mobility can be pathological.

*   **Exaggerated Anteversion:**
    *   Seen in early pregnancy or in multiparous women with a **pendulous abdomen** due to lax abdominal muscles.
    *   Can cause bladder irritability (frequency of micturition) due to pressure on the bladder.
*   **Restricted Mobility:**
    *   If an anteverted uterus is fixed and cannot be moved, it suggests pathology such as **[[pelvic inflammatory disease]]**, **[[endometriosis]]**, or malignancy.

#### **Mnemonic**

To remember the angles:
*   **A**nte**V**ersion = **A**xis of **V**agina (90°)
*   **A**nte**F**lexion = **A**xis of **F**undus (body) to cervix (120°)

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
