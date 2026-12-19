---
status: pending
tags: []
subject: Gynaecology
topic: Ectopic Gestation
up: 160
---

# Caesarian scar Ectopic Pregnancy

### **Cesarean Scar Ectopic Pregnancy**

#### **Definition**
**Cesarean scar pregnancy (CSP)** is a rare but increasingly common form of [[ectopic pregnancy]] where the gestational sac implants within the myometrium of a prior [[cesarean section]] scar. It is considered a precursor to the **placenta accreta spectrum** (placenta accreta, increta, or percreta) if the pregnancy continues.

#### **Epidemiology**
*   **Incidence:** The incidence is rising in parallel with the increasing rate of cesarean sections worldwide.
*   It is considered a significant maternal complication of cesarean delivery.

#### **Pathophysiology**
*   The conceptus migrates through a microscopic tract (fistula) within the scar tissue of the anterior lower uterine segment.
*   Implantation occurs deep within the fibrous tissue of the scar, covered by the myometrium and visceral peritoneum.

#### **Clinical Features**
*   **Symptoms:**
    *   Often asymptomatic in early gestation.
    *   Painless vaginal bleeding.
    *   Mild to moderate lower abdominal pain or discomfort.
    *   Pain and numbness over the abdominal scar.
*   **Signs:**
    *   Uterus may be non-tender or mildly tender.
    *   Cervical os is usually closed (unlike inevitable abortion).

#### **Diagnosis**
Early diagnosis is critical to prevent uterine rupture and hemorrhage. **Ultrasonography (USG)** is the primary imaging modality.

**1. Transvaginal Ultrasound (TVS) Criteria:**
*   **Empty Uterine Cavity:** The gestational sac is not in the fundus or body of the uterus.
*   **Empty Cervical Canal:** Distinguishes CSP from cervical pregnancy.
*   **Location:** The gestational sac is implanted in the **anterior part of the lower uterine segment** at the site of the previous CS scar.
*   **Myometrial Thinning:** Thinning or absence of healthy myometrium between the bladder wall and the gestational sac.
*   **> [!warning] Diagram Alert
> Ultrasound finding showing empty uterus, empty cervix, and gestational sac embedded in the anterior lower uterine segment with a thin myometrial layer between sac and bladder**

**2. Magnetic Resonance Imaging (MRI):**
*   Used if ultrasound findings are equivocal.
*   Helpful to assess the depth of invasion (myometrial/parametrial) and relationship with the bladder.

#### **Differential Diagnosis**
*   **Cervical pregnancy:** Sac is in the endocervical canal; the uterus has an "hourglass" shape.
*   **Inevitable [[abortion]]:** The sac is passing through the cervix but not implanted there; usually associated with an open os and cramping pain.
*   **Placenta Accreta:** In later pregnancy, CSP is virtually indistinguishable from early placenta accreta.

#### **Management**
Management is challenging due to the high risk of hemorrhage. The goal is termination of pregnancy and preservation of the uterus (if fertility is desired).

**1. Medical Management:**
*   **[[Methotrexate]] (MTX):**
    *   Systemic (Intramuscular) or local injection (into the gestational sac).
    *   Often combined with suction curettage or used as an adjunct to surgery.
    *   Requires hemodynamic stability and absence of rupture.

**2. Surgical Management:**
*   **Dilatation and Curettage (D&C) / Suction Evacuation:**
    *   High risk of perforation and massive hemorrhage.
    *   Often combined with guidance (USG) or preparatory measures (UAE).
*   **Surgical Excision:**
    *   **Laparotomy or Laparoscopy:** Excision of the scar tissue containing the pregnancy and resuturing of the defect (Wedge resection). This repairs the defect and may reduce recurrence risk.
*   **Hysterectomy:**
    *   Reserved for uncontrolled hemorrhage or uterine rupture where conservative measures fail.

**3. Interventional Radiology:**
*   **Uterine Artery Embolization (UAE):**
    *   Can be used to control hemorrhage or as a prophylactic measure before surgical evacuation.

#### **Complications**
*   **[[Uterine rupture]]:** High risk due to implantation in the weakened scar tissue.
*   **Massive Hemorrhage:** Life-threatening bleeding can occur spontaneously or during attempted removal.
*   **Placenta Accreta Spectrum:** If the pregnancy is not terminated, it almost invariably progresses to placenta accreta, increta, or percreta, necessitating complex management or hysterectomy later in pregnancy.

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
