---
status: pending
tags: []
subject: Obstetrics
topic: Hemorrhage In Early Pregnancy
up: 105
---

# Cervical Incompetence

### Cervical Incompetence (Cervical Insufficiency)

Cervical Incompetence is a structural weakness or functional defect of the Uterine Cervix, resulting in its inability to retain a pregnancy until term. It is the most common cause of Recurrent Pregnancy Loss in the second trimester. 

#### Etiology and Risk Factors
Anatomic abnormalities of the cervix account for 10-15% of all recurrent abortions. The etiology can be broadly divided into two categories:
*   **Congenital:** Congenital cervical incompetence is exceptionally rare. It is occasionally associated with structural Mullerian duct anomalies (e.g., septate or bicornuate uterus).
*   **Acquired:** Acquired anomalies are the most common cause. They typically result from prior mechanical trauma or surgical interventions, including:
    *   Prior forceful cervical dilatation (e.g., during [[Medical Termination of Pregnancy (as a measure of population Control)#Suction Evacuation|Suction Evacuation]] or [[Dilatation and Curettage#Dilatation and Curettage|Dilatation and Curettage]]).
    *   Obstetric trauma (e.g., deep cervical tears during a previous vaginal delivery).
    *   Previous cervical surgeries (e.g., cone biopsy or LEEP for cervical dysplasia).

#### Clinical Presentation
Patients with a true Cervical Incompetence typically present with a highly characteristic obstetric history:
*   **Painless Cervical Dilatation:** Unlike a standard miscarriage which presents with painful cramping, cervical incompetence is hallmarked by silent, painless dilatation of the cervix.
*   **Second Trimester Abortion:** A history of two or more consecutive mid-trimester pregnancy losses (typically between 16 and 24 weeks) is a major clinical red flag.
*   **[[Premature Rupture of Membranes]] (PROM):** Patients often present with sudden bulging of fetal membranes into the vagina followed by rupture, leading to rapid, painless expulsion of the fetus.

#### Diagnosis
The diagnosis of an Incompetent Cervix is primarily based on a classic obstetric history, supported by imaging studies:
*   **Transvaginal Sonography (TVS):** The gold standard imaging modality during pregnancy. It characteristically reveals a shortened Cervical Length and a classic **funneling of the internal os** (often described as taking a U or V shape).
*   **[[Hysterosalpingography]] (HSG):** Performed in the non-pregnant state (specifically the premenstrual phase). A normal competent cervix shows a narrow canal, while an incompetent cervix demonstrates a pathognomonic widened funnel shadow.

> [!warning] Diagram Alert
> Ultrasound and HSG comparative images showing the characteristic funneling of the internal cervical os in a patient with cervical incompetence.

> **Mnemonic for Cervical Incompetence: P-R-O-M**
> *   **P** - **Painless** cervical dilatation 
> *   **R** - **Recurrent** second-trimester losses
> *   **O** - **Os** funneling seen on ultrasound
> *   **M** - **McDonald** or Shirodkar cerclage for management

#### Management
The definitive treatment for Cervical Incompetence is surgical reinforcement of the weak cervix using a Cervical Cerclage (encirclage operation). 

*   **Timing:** An elective cerclage is typically placed prophylactically between **14 and 16 weeks** of gestation. In cases where funneling is incidentally found on ultrasound later in the second trimester, an emergency/rescue cerclage can be attempted.
*   **Suture Removal:** The suture is removed at 37 weeks, or immediately upon the onset of active labor or rupture of membranes, to prevent severe cervical lacerations or uterine rupture.

##### Types of Cervical Cerclage
There are two primary transvaginal techniques utilized by obstetricians:

| Feature | McDonald Operation | Shirodkar Operation |
| :--- | :--- | :--- |
| **Surgical Approach** | Simple purse-string suture placed around the cervicovaginal junction. | More complex; requires mucosal dissection to place the suture closer to the internal os. |
| **Bladder Dissection** | Not required. | A transverse incision is made on the anterior cervix mucosa, and the bladder is pushed cephalad. |
| **Suture Material** | Typically a non-absorbable monofilament. | A 5-mm Mersilene tape on a swaged-on needle is passed anteriorly to posteriorly, then back anteriorly. |
| **Knot Placement** | Knot is left exposed in the vagina. | The Mersilene tape is tied snugly, and the cervical mucosa is closed over it with chromic sutures to completely bury the knot. |
| **Ease of Removal** | Easily clipped and removed in the outpatient clinic. | Requires anesthesia to unbury the knot for removal, or it can be left in place permanently if the patient opts for an elective [[Cesarean Section]] for delivery. |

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
