---
status: pending
tags: []
subject: Obstetrics
topic: Operative Obstetrics
up: 264
---

# Management of Uterine Perforation

#### **Recognition and Diagnosis**
*   **Clinical Suspicion:** [[Uterine perforation]] is typically recognized when a surgical instrument (such as a uterine sound, cervical dilator, or curette) passes without resistance deep into the pelvis, extending beyond the expected measured length of the uterine cavity.
*   **Risk Factors:** Perforation is more common when the procedure is performed on a retroverted uterus. 
*   **Hysteroscopic Signs:** During [[hysteroscopy]], a complete perforation is characterized by a sudden inability to distend the endometrial cavity and a complete loss of the visual field.

#### **Immediate Action**
*   The operative procedure must be **stopped immediately** to prevent further trauma to the myometrium or adjacent abdominal organs.
*   Assess the patient's hemodynamic status immediately and secure an intravenous access for fluid resuscitation.

#### **Expectant (Conservative) Management**
Expectant management is appropriate under carefully selected circumstances where the risk of internal injury or severe bleeding is low.
*   **Indications:** Observation is usually sufficient if the perforation is small and blunt, such as one produced by a uterine sound or a narrow cervical dilator.
*   **Monitoring Protocol:**
    *   Admit the patient for strict monitoring of vital signs (blood pressure, pulse, temperature, and respiratory rate) to detect early signs of [[hypovolemic shock]] or sepsis.
    *   Observe for signs of visceral trauma or [[peritonitis]]. The patient should be instructed to report any symptoms of increasing abdominal pain, nausea, vomiting, or fever.
*   **Medical Therapy:** Administration of intravenous fluids and prophylactic broad-spectrum antibiotics is instituted to prevent ascending infections and [[pelvic inflammatory disease]].

#### **Surgical Management (Laparoscopy or [[Septic Abortion#Laparotomy|Laparotomy]])**
Active surgical intervention is mandated when there is a high risk of active bleeding or damage to the surrounding structures.
*   **Indications for Surgery:**
    *   Perforations caused by sharp or active instruments (e.g., suction curette, sharp curette, ovum forceps, or activated electrosurgical/laser tips) due to the high risk of damage to adjacent viscera.
    *   Evidence of severe intraperitoneal hemorrhage, dropping hematocrit, or hemodynamic instability.
    *   Suspicion of mechanical or thermal injury to the bowel, [[ureter]], or [[urinary bladder]].
*   **Surgical Approach and Procedures:**
    *   **Laparoscopy:** Readily allows for the direct visualization of the [[uterus]] to confirm the perforation site and achieve hemostasis. However, the surgeon must be cautious as occult mechanical or thermal injuries to the bowel or [[bladder]] can be difficult to detect solely via laparoscope. 
    *   **Laparotomy:** Indicated in hemodynamically unstable or moribund patients. Immediate abdominal entry is required to clamp bleeding vessels and restore blood volume.
    *   **Organ Inspection:** A thorough and meticulous inspection of the gut, omentum, and pelvic viscera is mandatory to rule out any associated injuries.
    *   **Definitive Treatment:** The uterine tear is sutured to achieve hemostasis. In cases of massive, uncontrollable hemorrhage or severe sepsis (such as following an unsafe abortion), a life-saving [[hysterectomy]] may have to be performed irrespective of the patient's parity.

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
