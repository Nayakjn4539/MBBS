---
status: pending
tags: []
subject: Obstetrics
topic: Hemorrhage In Early Pregnancy
up: 103
---

# Missed Miscarriage

**Missed Miscarriage** (also known as **early fetal demise** or **missed abortion**) is defined as a clinical condition where the [[Human Chorionic Gonadotropin|fetus]] is dead but is retained inside the [[uterus]] for a variable period. 

---

### Pathology
The exact causes for the prolonged retention of the dead fetus in the uterine cavity are not clearly understood. The pathological changes vary depending on the gestational age at which the demise occurs:

*   **Before 12 weeks:** The pathological process differs slightly, as the ovum is more or less completely surrounded by the chorionic villi.
*   **Beyond 12 weeks:** The retained fetus undergoes aseptic degenerative changes, becoming macerated or mummified. The **liquor amnii** (amniotic fluid) gradually gets absorbed. The **placenta** becomes pale, thin, and may become abnormally adherent to the uterine wall.

---

### Clinical Features
Patients with a missed miscarriage often present with very subtle signs, and the condition is frequently discovered incidentally during a routine prenatal check-up.

*   **Asymptomatic:** The patient may not experience any active pain or heavy bleeding.
*   **Regression of Pregnancy Signs:** There is a notable subsidence of symptoms of pregnancy, such as nausea, vomiting, and breast engorgement.
*   **Uterine Size Discrepancy:** On pelvic examination, the size of the uterus is found to be smaller than the calculated period of amenorrhea.
*   **Cervical Status:** The external cervical os remains closed.
*   **Vaginal Discharge:** The patient may report a dark brown vaginal discharge or spotting, but typically lacks the active bright red bleeding seen in an inevitable or incomplete abortion.

---

### Investigations and Diagnosis
The definitive diagnosis relies heavily on **[[Ultrasonography]]** (preferably Transvaginal sonography).

*   **Absent Cardiac Activity:** The most definitive sign is the absence of fetal cardiac activity in an embryo of a size that should normally exhibit a heartbeat.
*   **Blighted Ovum (Silent Miscarriage):** This is a specific sonographic diagnosis characterized by an empty gestational sac. It is diagnosed when there is an absence of a fetal pole in a gestational sac with a diameter of 3 cm or more.
*   **Abnormal Sac Morphology:** The gestational sac may appear collapsed, distorted, or empty.
*   **Fetal Changes:** In cases where the demise happens slightly later, ultrasound may show the collapse of the [[fetal skull]] bones (Spalding's sign).

> [!warning] Diagram Alert
> ultrasound image comparing a normal gestational sac with a fetal pole and cardiac activity versus an empty, collapsed gestational sac seen in a blighted ovum/missed miscarriage

---

### Management
Once a missed miscarriage is diagnosed, the uterus must be evacuated to prevent complications such as sepsis or maternal coagulation disorders. The choice of management depends on the gestational age, patient preference, and clinical stability.

#### Medical Management
Medical methods are highly effective and avoid the risks associated with surgical instrumentation.
*   **[[Misoprostol]]:** Prostaglandin E1 analogue used to induce cervical ripening and uterine contractions. Vaginal or sublingual Misoprostol is highly effective in expelling the retained products of conception.
*   **[[Corticosteroid Antagonists#Mifepristone|Mifepristone]] and Misoprostol Combination:** Mifepristone (an anti-progestin) followed by Misoprostol provides a high success rate for medical evacuation.

#### Surgical Management
Surgical intervention is indicated if medical management fails, if there is heavy bleeding, or if the patient desires an immediate resolution.
*   **Vacuum Aspiration / [[Medical Termination of Pregnancy (as a measure of population Control)#Suction Evacuation|Suction Evacuation]]:** The preferred surgical method for first-trimester miscarriages. It involves the suction of the products of conception under local or general anesthesia.
*   **[[Dilatation and Evacuation]] (D&E):** Preferred for gestations beyond 12 weeks. This involves the mechanical dilatation of the cervix followed by the evacuation of the uterine cavity.

#### Supportive Care
*   **Rh Isoimmunization Prophylaxis:** Administration of Anti-D immunoglobulin is mandatory for all Rh-negative, non-immunized women following the evacuation.
*   **Psychological Support:** Address the emotional trauma and provide counseling regarding future pregnancies. 

> **Mnemonic to remember the presentation of Missed Miscarriage:**
> **DEAD**
> **D** - **D**iminished symptoms of pregnancy
> **E** - **E**mpty sac or absent fetal heart rate on ultrasound
> **A** - **A**menorrhea period is greater than the actual uterine size
> **D** - **D**ark brown discharge with a closed cervical os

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
