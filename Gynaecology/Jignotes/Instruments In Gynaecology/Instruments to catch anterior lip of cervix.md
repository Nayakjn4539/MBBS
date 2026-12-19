---
status: pending
tags: []
subject: Gynaecology
topic: Instruments In Gynaecology
up: 348
---

### Instruments to Catch the Anterior Lip of the Cervix

In gynecological and obstetrical procedures, stabilizing the cervix is a critical initial step. The choice of instrument depends largely on the consistency of the cervix (pregnant vs. non-pregnant), the nature of the procedure, and the need to minimize trauma.

> [!warning] Diagram Alert
> Drawing of the tips of Vulsellum, Tenaculum, and Allis forceps side-by-side to show the difference in teeth/grip mechanism

---

#### 1. Multiple Toothed Vulsellum

This is one of the most traditional instruments used to grasp the cervical lip.

*   **Description:**
    *   It is a long, metallic instrument.
    *   The tip possesses multiple small, sharp teeth (usually 2 to 4 on each blade) that interlock when the instrument is closed.
    *   It has a catch lock at the handle to maintain the grip without continuous manual pressure.
    *   The jaws are slightly curved to accommodate the curve of the birth canal.

*   **Uses:**
    *   **Diagnostic Procedures:** Used to grasp the anterior lip of the cervix to provide counter-traction during procedures like [[dilatation and curettage]] (D&C).
    *   **Therapeutic Procedures:** Used in cervical biopsy, insertion of intrauterine devices (though tenaculum is preferred), and anterior colporrhaphy.
    *   **Vaginal Hysterectomy:** Used to pull the cervix down to test for uterine descent (traction).

*   **Disadvantages and Contraindications:**
    *   **Trauma:** It is a traumatic instrument. The multiple teeth puncture the tissue, leading to bleeding and multiple small lacerations.
    *   **Soft Cervix:** It should **not** be used on a soft, vascular cervix (e.g., during pregnancy or immediately postpartum) as it can easily tear through the friable tissue, causing significant cervical laceration and hemorrhage.
    *   **Cervicitis:** Contraindicated in acute cervicitis due to increased vascularity and friability.

---

#### 2. Square-Jaw Single-Tooth Tenaculum

This is often simply referred to as a **Tenaculum**. It provides a secure grip with a single point of puncture.

*   **Description:**
    *   A forceps-like instrument where each jaw terminates in a single, sharp, inward-pointing tooth.
    *   When closed, the teeth overlap or meet to pierce the tissue completely.
    *   It creates a "square" shape when closed, allowing it to encompass the cervical lip.

*   **Uses:**
    *   **Stabilization:** Excellent for steadying the cervix during intrauterine procedures such as the insertion of a uterine sound or intrauterine contraceptive device (IUCD/IUD).
    *   **Hysterectomy:** Used to grasp the cervix during vaginal hysterectomy or [[abdominal hysterectomy]].
    *   **Testing Tubal Patency:** Used during [[hysterosalpingography]] (HSG) to hold the cervix and create a seal with the cannula.

*   **Advantages over Vulsellum:**
    *   Although it punctures the tissue, the single-point injury is often cleaner and may bleed less than the multiple punctures of a vulsellum in a firm cervix.
    *   It provides a very secure hold on a firm, non-pregnant cervix.

---

#### 3. Allis Tissue Forceps

While primarily a tissue-holding forcep for fascia and skin edges, it is the instrument of choice for the cervix in specific obstetric conditions.

*   **Description:**
    *   The blades have a gap between them when the instrument is closed, accommodating thick tissue.
    *   The tip consists of multiple small, blunt serrations or teeth that grip firmly without crushing or puncturing as deeply as a vulsellum.

*   **Uses (Specific to Cervix):**
    *   **Obstetrics:** Used to grasp the anterior lip of the cervix in **pregnant women** undergoing [[dilatation and evacuation]] (D&E) or [[Medical Termination of Pregnancy (as a measure of population Control)#Suction Evacuation|suction evacuation]].
    *   **Soft Cervix:** Preferred over the vulsellum when the cervix is soft and vascular to prevent the instrument from tearing through the tissue ("cutting out").
    *   **Cervical Repair:** Used to hold the edges of the cervix during the repair of a cervical tear.

*   **Mechanism of Action:**
    *   It holds the tissue by friction and compression rather than by deep puncture, minimizing trauma to soft tissues.

---

#### 4. Sponge Holding Forceps

This is an atraumatic instrument primarily used for swabbing but has critical applications in grasping the cervix.

*   **Description:**
    *   Long instrument with ring-shaped, serrated tips.
    *   It has a ratchet lock to maintain a hold on the tissue or swab.
    *   It is blunt and does not have sharp teeth.

*   **Uses (Specific to Cervix):**
    *   **Postpartum Inspection:** It is the standard instrument used to grasp the **postpartum cervix** (which is flabby and edematous) to look for traumatic PPH or [[Cervical and Vaginal Tears#Cervical Tears|cervical tears]] after delivery. Usually, two pairs are used to "walk" around the circumference of the cervix.
    *   **Cervical Cerclage:** Used to hold the cervix during encirclage operations (e.g., Shirodkar or McDonald stitch) for [[cervical incompetence]] as it minimizes bleeding.
    *   **Antiseptic Painting:** Used to hold gauze for cleaning the vagina and cervix prior to any vaginal procedure.

---

### Comparison of Instruments Based on Cervical Consistency

| Cervical Consistency | Preferred Instrument | Reason |
| :--- | :--- | :--- |
| **Firm / Non-Pregnant** | Multiple Toothed Vulsellum or Single Toothed Tenaculum | Requires strong grip; tissue resists tearing. |
| **Soft / Early Pregnancy** (e.g., MTP, D&E) | Allis Tissue Forceps | Vulsellum may tear through friable tissue; Allis provides grip with less trauma. |
| **Very Soft / Postpartum** | Sponge Holding Forceps | Atraumatic; prevents bleeding from highly vascularized, edematous tissue. |

---

### Mnemonic for Cervical Instruments

**"VATS"** the way to hold the cervix!

*   **V** - **V**ulsellum (Multiple teeth, non-pregnant)
*   **A** - **A**llis (Soft cervix, pregnancy/D&E)
*   **T** - **T**enaculum (Single tooth, firm grip, HSG/IUCD)
*   **S** - **S**ponge Holder (Postpartum, cerclage, atraumatic)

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
