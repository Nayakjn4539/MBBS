---
status: pending
tags: []
subject: Obstetrics
topic: Injuries To The Birth Canal
up: 206
---
# Cervical and Vaginal Tears

### Cervical Tears

Cervical lacerations are common complications of childbirth, particularly following [[operative vaginal delivery]] or precipitate labor. While minor lacerations are physiological and heal spontaneously, deep tears can result in life-threatening [[postpartum hemorrhage]] (PPH).

#### Incidence and Classification
*   **Superficial Lacerations:** Seen in more than 50% of all vaginal deliveries. These are mostly less than 0.5 cm in length and seldom require surgical repair.
*   **Deep Lacerations:** Less frequent but clinically significant. The incidence is approximately 1.1% in nulliparous women and 0.5% in multiparous women. 

#### Clinical Features and Diagnosis
*   **Cardinal Sign:** A deep cervical tear should *always* be suspected in women who experience profuse vaginal bleeding during or after the third stage of labor, **particularly if the [[uterus]] is firmly contracted**. 
*   Routine inspection of the cervix is highly recommended following any major operative vaginal delivery (e.g., forceps or [[vacuum extraction]]), even in the absence of obvious third-stage bleeding. 
*   **Examination Technique:** 
    *   The flabby, postpartum cervix can interfere with simple digital examination; visual inspection is mandatory.
    *   Adequate exposure is achieved by having an assistant apply firm downward fundal pressure on the uterus while the operator uses right-angle vaginal wall retractors or a Sims' posterior vaginal speculum.
    *   Two or three sponge holding forceps are applied to the cervical lips (approximately 2 cm apart). The operator progresses in a circular manner (e.g., 12 o'clock, 2 o'clock, 4 o'clock) around the entire 360° of the cervical edge to inspect for disruptions.

#### Complications of Cervical Tears
*Mnemonic for Early Complications: **4 B's***
*   **B**leeding (Severe postpartum hemorrhage due to major vessel involvement)
*   **B**road ligament hematoma (Extension of the tear into the lateral fornices)
*   **B**acteria (Pelvic cellulitis due to tracking of infection)
*   **B**lood clots ([[Thrombophlebitis]])

*Late Complications:*
*   Cervical ectropion.
*   [[Cervical incompetence]] leading to mid-trimester spontaneous abortion in subsequent pregnancies.

#### Management and Surgical Repair
Treatment is dictated by the size of the tear and the presence of active bleeding.

| Tear Characteristics | Management Strategy |
| :--- | :--- |
| **< 2 cm & No Active Bleeding** | Conservative management. Leave alone; usually heals rapidly without intervention. |
| **Deep Tear / Active Bleeding** | Immediate surgical repair. |
| **Extension into Lower Uterine Segment** | Immediate [[Septic Abortion#Laparotomy\|laparotomy]] to address internal damage and secure hemostasis. |

**Steps for Surgical Repair of a Bleeding Cervical Tear:**
1.  **Preparation:** Place the patient in the lithotomy position with excellent lighting. Ensure adequate anesthesia (often general anesthesia) and vigorous blood replacement if necessary. 
2.  **Visualization:** Retract the vaginal walls using a Sims' posterior vaginal speculum and vaginal wall retractors.
3.  **Grasping the Cervix:** Hold the torn edges of the cervix using sponge holding forceps to bring the defect into clear view.
4.  **Suturing:** 
    *   *Crucial Step:* Identify the apex (topmost point) of the tear. 
    *   Place the first stitch **above the apex** to ligate any retracting bleeding vessels.
    *   Use absorbable sutures (such as chromic catgut or polyglactin 910).
    *   Close the defect using either interrupted or continuous stitches.
5.  **Refractory Bleeding:** If bleeding persists despite suturing, pressure packing may be attempted. In cases of failed surgical repair or high cervical tears, angiographic embolization or [[hysterectomy]] may be necessary to achieve hemostasis.

> [!warning] Diagram Alert
> Illustration showing a postpartum cervix grasped by sponge-holding forceps, highlighting a lateral cervical tear, with the first needle bite placed 1 cm above the apex of the laceration.

---

### Vaginal Tears

Lacerations of the [[vagina]] can occur independently or in conjunction with [[perineal tears]] and cervical lacerations. They are frequently caused by overdistension of the birth canal or instrumental manipulations.

#### Etiology and Pathophysiology
*   **Instrumental Delivery:** The use of obstetric forceps or vacuum extraction significantly increases the risk of vaginal wall lacerations.
*   **Precipitate Labor:** Rapid descent of the fetal head gives the vaginal tissues insufficient time to stretch.
*   **Fetal Macrosomia:** Large fetal size causes extreme tissue distension.
*   **Levator Sling Injuries:** Overdistension can stretch and tear the levator ani muscles. Diminished tone from this muscle fiber separation can lead to late complications like pelvic organ prolapse and stress urinary incontinence.

#### Diagnosis and Complications
*   Extensive vaginal tears should immediately prompt the physician to search for occult, deeper injuries, such as retroperitoneal hemorrhage, peritoneal perforation, or [[uterine rupture]]. 
*   Hidden bleeding beneath the intact vaginal mucosa can lead to a vaginal hematoma, presenting with intense pain and hypovolemia out of proportion to visible blood loss.

#### Surgical Management
*   **Exploration:** Deep vulvovaginal lacerations require thorough intrauterine exploration to rule out a concurrent uterine tear.
*   **Suture Repair:** Anatomic approximation of the torn vaginal layers is required. 
*   **Supportive Measures:** Because deep tears can bleed profusely, the repair *must* be performed with effective [[analgesia]] or anesthesia, adequate assistance, and immediate availability of [[Cross Matching and Principles of Blood Transfusion|blood transfusion]] protocols.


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
