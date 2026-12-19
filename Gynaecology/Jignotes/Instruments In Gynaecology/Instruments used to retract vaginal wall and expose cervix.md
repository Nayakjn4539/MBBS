---
status: pending
tags: []
subject: Gynaecology
topic: Instruments In Gynaecology
up: 347
---

# Instruments used to retract vaginal wall and expose cervix

### Sims’ Double-Bladed Posterior Vaginal Speculum (Duckbill Speculum)

This is a non-self-retaining speculum widely used in gynecological examinations and surgeries.

**Description and Features:**
*   **Design:** It is double-bladed with blades of unequal breadth at either end, connected by a handle. It resembles a duck's bill Duckbill speculum.
*   **Groove:** A longitudinal groove is present in the center of the blades to allow drainage of secretions or blood.
*   **Usage:** It is usually inserted with the patient in the Sims' lateral position (left lateral semi-prone) or lithotomy position.
*   **Function:** It is primarily used to retract the **posterior vaginal wall** to expose the anterior wall and cervix. Because the vagina is a potential space, retracting the posterior wall allows air to enter (ballooning), which separates the rugae and facilitates visualization.
*   **Requirement:** It is **non-self-retaining** and always requires an assistant to hold it.

**Uses:**
1.  **Diagnostic:**
    *   Routine gynecological examination (especially for Vesicovaginal fistula (VVF) or prolapse).
    *   To diagnose and repair Cervical tears.
    *   To collect vaginal discharge for culture.
2.  **Therapeutic/Operative:**
    *   [[Dilatation and Curettage#Dilatation and Curettage|Dilatation and Curettage]] (D&C).
    *   Insertion and removal of vaginal packing.
    *   Colpotomy (incision in the posterior cul-de-sac).
    *   Removal of cervical polyps.
    *   First-trimester [[Medical Termination of Pregnancy (MTP)]] (MTP).

> [!warning] Diagram Alert
> Drawing of a Sims' double-bladed speculum showing the two blades of different sizes and the central handle groove

---

### Sims’ Anterior Vaginal Wall Retractor

**Description:**
*   It is a long, rod-like instrument with a shaft and oval, fenestrated loops at both ends.
*   It is used in conjunction with the Sims' speculum.

**Uses:**
*   To retract the **anterior vaginal wall** while the Sims' speculum retracts the posterior wall, thereby providing a clear view of the Cervix.
*   Occasionally used as a blunt curette to remove products of conception or membranes in cases of [[Postpartum hemorrhage]] (PPH).

---

### Cusco’s Bivalve Self-Retaining Vaginal Speculum

This is the most common instrument used in outpatient departments (OPD) as it does not require an assistant.

**Description:**
*   **Design:** It has two hinged blades (bivalve) that can be opened and closed by a handle.
*   **Mechanism:** It is **self-retaining** due to a screw mechanism that locks the blades in an open position.
*   **Advantages:** 
    *   Can be used in the dorsal position without an assistant.
    *   Provides a direct view of the cervix.
*   **Disadvantages:** It provides a limited view of the anterior and posterior vaginal walls because they are covered by the blades.

**Uses:**
*   **Routine Examination:** Pap smear collection (screening for cervical cancer).
*   **Visual Inspection:** Looking for cervical erosions, polyps, or discharge.
*   **Minor Procedures:**
    *   Colposcopy.
    *   Insertion and removal of Intrauterine Contraceptive Devices (IUCD) like Cu-T.
    *   [[Endometrial biopsy]] and cervical punch biopsy.
    *   Intrauterine insemination (IUI).

> [!warning] Diagram Alert
> Image of Cusco’s speculum in open and closed positions focusing on the screw mechanism

---

### Auvard’s Weighted Self-Retaining Posterior Vaginal Speculum

**Description:**
*   **Design:** It has a wide blade for vaginal retraction and a heavy metal ball/weight at the other end (pendulum).
*   **Mechanism:** It is **self-retaining** because the angle between the handle and blade is less than 90°, and the weight exerts a constant downward pull.
*   **Groove:** The handle typically has a channel to allow blood or discharge to drain into a kidney tray.
*   **Condition:** It requires the patient to be in the **lithotomy position**, usually under anesthesia/sedation, as prolonged use can cause perineal pain.

**Uses:**
*   Primarily used in vaginal surgeries where continuous posterior retraction is needed without occupying an assistant's hand.
*   Vaginal hysterectomy.
*   Anterior colporrhaphy (cystocele repair).
*   Fothergill’s operation (Manchester repair) for uterine prolapse.

> [!warning] Diagram Alert
> Illustration of Auvard's speculum showing the weighted ball and the drainage channel on the handle

---

### Comparison: Sims' vs. Cusco's Speculum

| Feature | Sims' Speculum | Cusco's Speculum |
| :--- | :--- | :--- |
| **Retention** | Non-self-retaining (needs assistant) | Self-retaining (screw lock) |
| **Vaginal Wall View** | Excellent visualization of anterior and lateral walls | Poor (walls covered by blades) |
| **Cervix View** | Good (requires anterior retractor) | Excellent |
| **Patient Position** | Sims' lateral or Lithotomy | Dorsal or Lithotomy |
| **Primary Use** | Vaginal surgeries (D&C, VVF) | OPD procedures (Pap smear, Cu-T) |
| **Blade Type** | Double-ended (duckbill) | Bivalved (hinged) |

---

### Other Retractors Used in Gynecological Surgery

While the above are the primary specula, other retractors are used during operative procedures:

1.  **Fergusson’s Tubular Speculum:** A cylindrical tube used historically. Insertion requires an obturator. It allows visualization of the cervix but not the vaginal walls.
2.  **Doyen's Retractor:**
    *   A broad, curved blade (abdominal retractor).
    *   **Uses:** Used in abdominal hysterectomy to retract the abdominal wall, bladder, or posterior vaginal wall. Also used in [[Cesarean section]] (LSCS) to retract the bladder.
3.  **Right Angle Retractor / Deaver Retractor:**
    *   Used in vaginal hysterectomy to retract lateral vaginal walls or the bladder.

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
