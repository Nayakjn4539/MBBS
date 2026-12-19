---
status: pending
tags: []
subject: Gynaecology
topic: Injuries Of Genital And Intetstinal Tract
up: 266
---

# Uterine Perforation

**Uterine perforation** is a traumatic breach of the uterine wall, typically occurring as an iatrogenic complication of intrauterine procedures. It is a potentially life-threatening event requiring immediate recognition and appropriate management.

### Etiology and Risk Factors

Perforation is most commonly associated with instrumental manipulation of the uterus.

**1. Procedural Causes:**
*   **Suction Evacuation/MTP:** This is a common cause, especially as the procedure is essentially blind. The risk increases with advancing gestational age.
*   **Dilation and Curettage (D&C):** Often occurs during uterine sounding or cervical dilation.
*   **Hysteroscopy:** Can occur during cervical dilation, positioning of the hysteroscope, or during operative procedures (e.g., resection of septa or myomas).
*   **IUCD Insertion:** Perforation may occur at the time of insertion, leading to a translocated device.
*   **Others:** Evacuation of [[hydatidiform mole]], destruction operations.

**2. Anatomical and Pathological Risk Factors:**
*   **Uterine Position:** A retroverted uterus is at higher risk as the operator may misjudge the axis.
*   **Cervical Conditions:** Cervical stenosis or rigidity requiring forceful dilation.
*   **Uterine Wall Integrity:**
    *   Scars from previous [[cesarean section]] or [[Myomectomy#Myomectomy|myomectomy]].
    *   Infection (e.g., Pyometra) making the wall friable.
    *   Malignancy (e.g., Endometrial carcinoma, [[Gestational trophoblastic neoplasia]]).
    *   Postmenopausal atrophy.

### Clinical Diagnosis

Diagnosis is often immediate (intraoperative), but can be delayed.

**1. Intraoperative Signs:**
*   **"Loss of Resistance":** The instrument passes without resistance deep into the pelvis, beyond the expected length of the uterine cavity determined by vaginal examination or sounding.
*   **Loss of Distension (Hysteroscopy):** The endometrial cavity fails to distend, and the visual field is lost.
*   **Hemorrhage:** Sudden, unexplained vaginal bleeding.
*   **Visceral Retrieval:** Aspiration or retrieval of omentum, bowel loops, or yellow fatty tissue through the cervix.
*   **Visualization:** In laparoscopic-assisted procedures, the instrument is seen passing through the uterine serosa.

**2. Postoperative/Delayed Signs:**
*   **Pain:** Persistent or increasing abdominal pain.
*   **Hemodynamic Instability:** Signs of [[hypovolemic shock]] (tachycardia, hypotension) due to intraperitoneal bleeding.
*   **Peritonitis:** Fever, guarding, rigidity, and abdominal distension.
*   **Bleeding:** Excessive vaginal bleeding.

> [!warning] Diagram Alert
> Illustration showing a uterine sound perforating the fundus of a retroverted uterus

### Investigations

If perforation is suspected but not clinically obvious, or to assess complications:
*   **Ultrasound (USG):** To look for free fluid in the Pouch of Douglas or a broad ligament hematoma.
*   **Laparoscopy:** The gold standard for confirming perforation and assessing visceral injury.
*   **Serial Hematocrit:** To monitor for concealed hemorrhage.

### Management

The management depends on the mechanism of injury (blunt vs. sharp/thermal), the location (midline vs. lateral), and the patient's hemodynamic status.

**1. Immediate Steps:**
*   **Stop the procedure** immediately.
*   Leave the instrument in place (if safe) to help localize the defect (controversial, often removed to prevent further damage).
*   Assess vital signs for shock.
*   Administer intravenous fluids and cross-match blood.
*   Administer uterotonics ([[Oxytocin]] or Methergine) to contract the uterus and reduce bleeding.
*   Start broad-spectrum antibiotics.

**2. Conservative Management:**
Selected patients can be managed by observation.

| Criteria for Conservative Management | Protocol |
| :--- | :--- |
| **Hemodynamically stable** patient | Close monitoring of vitals (Pulse, BP) |
| **Small perforation** (e.g., by sound or narrow dilator) | Serial hematocrit/hemoglobin assessment |
| **Midline perforation** (less vascular) | Bed rest and analgesics |
| No evidence of **bowel injury** or severe bleeding | Antibiotic coverage |
| **Uterus is empty** (procedure completed) | Discharge with warning signs instructions |

**3. Surgical Management:**
Surgical intervention (Laparoscopy or Laparotomy) is indicated in specific high-risk scenarios.

*   **Indications for Surgery:**
    *   Hemodynamic instability (Hypovolemia/Shock).
    *   **Lateral perforation:** High risk of injury to the uterine artery or broad ligament vessels.
    *   **Large defects:** Caused by large cannulas or curettes.
    *   **Visceral injury suspected:** Suction cannula perforation (risk of bowel aspiration) or thermal injury (electrosurgery/laser).
    *   **Incomplete procedure:** If products of conception remain and cannot be safely removed vaginally.

*   **Surgical Procedures:**
    *   **Laparoscopy:** Preferred for diagnosis and repair of small defects in stable patients.
    *   **Laparotomy:** Required for massive hemorrhage, complex bowel injuries, or if laparoscopic skills/equipment are unavailable.
    *   **Repair:** The rent is sutured. If there is injury to the bowel or bladder, it must be repaired.
    *   **Hysterectomy:** May be necessary if there is uncontrollable hemorrhage, extensive damage, or in cases of placenta accreta.

### Complications

*   **Hemorrhage:** Intraperitoneal bleeding or Broad ligament hematoma.
*   **Visceral Injury:** Trauma to the bowel, [[bladder]], or [[ureter]].
*   **Thermal Injury:** In hysteroscopy, electrical burns to bowel may cause delayed perforation and peritonitis.
*   **Infection:** [[Pelvic inflammatory disease]], Peritonitis, or Sepsis.
*   **Future Pregnancy Risks:** Risk of [[Uterine rupture]] during subsequent labor, especially if the perforation scar is extensive.

### Prevention

*   **Pre-operative Assessment:** Confirm uterine position and size by bimanual examination before instrumentation.
*   **Cervical Priming:** Use of [[Misoprostol]] or Laminaria tents to soften the cervix reduces force required for dilation.
*   **Technique:**
    *   Hold the dilator with the fourth and fifth fingers resting on the perineum to act as a "brake" and prevent forceful insertion.
    *   Use ultrasound guidance for difficult cases.

### Mnemonic for Management: STOP

*   **S** - **Stop** procedure immediately.
*   **T** - **Tone** up the uterus (Oxytocics).
*   **O** - **Observe** vitals (Pulse, BP, Bleeding).
*   **P** - **Proceed** to Laparoscopy/Laparotomy if unstable or visceral injury suspected.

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
