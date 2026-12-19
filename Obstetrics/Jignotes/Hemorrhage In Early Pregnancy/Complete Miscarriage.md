---
status: pending
tags: []
subject: Obstetrics
topic: Hemorrhage In Early Pregnancy
up: 101
---
# Complete Miscarriage
A complete miscarriage (or complete abortion) is defined as the spontaneous expulsion of the entire products of conception from the uterine cavity before the period of viability. 
### 1. History
- Commonly, the expulsion event takes place at home.
- **Before Expulsion:** History of several hours of heavy vaginal bleeding accompanied by severe pelvic or lower abdominal cramping.
- **Expulsion:** History of passage of a **fleshy mass, tissue, or fetus** per vaginam.
- **After Expulsion:**
    - **Abdominal pain and cramping subside**.
    - **Vaginal bleeding becomes trace, minimal, or stops completely**.
### 2. Physical and Pelvic Examination
- **Vital Signs:** Assess pulse rate and blood pressure initially to confirm hemodynamic stability.
- **Uterus:** **Smaller than the period of amenorrhea** (or normal/slightly bulky in size) and **firmer / well-contracted**. Mild uterine tenderness may be present.
* **Pelvic Examination**:
	* **Speculum Examination**: Reveals minimal to no active bleeding escaping through the external os.
	* **Bimanual Examination**: The cervical os is found to be tightly closed. The overall size of the [[uterus]] is smaller than the calculated period of amenorrhea (smaller than dates) and feels firm.
### 3. Examination of Expelled Tissue (Abortus)
- Patients should be encouraged to bring any passed tissue for inspection.
- Gross examination of the expelled fleshy mass confirms it is **complete** (an intact gestational sac/complete gestation).
- _Critical Clinical Caveat:_ Passed tissue may represent a complete gestation, blood clots, or a **decidual cast** (a sloughed layer of endometrium taking the shape of the uterine cavity, which can mimic a collapsed gestational sac and is classically associated with ectopic pregnancy).
## Investigations and Diagnosis
### 1. Transvaginal [[Ultrasonography]] (TVS)
- **Characteristic Findings:**
    - **Empty uterine cavity**.
    - **Minimally thickened endometrium** (endometrial thickness **< 15 mm**) without a gestational sac.
- **Diagnostic Limitation (Ruling Out Ectopic Pregnancy):**
    - Finding an empty uterus with an endometrial thickness < 15 mm does **not** guarantee a recent intrauterine pregnancy.
    - In women presenting with heavy bleeding, an empty uterus (< 15 mm), and a presumed clinical diagnosis of completed miscarriage, **6%** are subsequently proven to have an **ectopic pregnancy**.
    - **Rule for Definite Diagnosis:** A complete miscarriage **cannot be diagnosed with certainty** unless either:
        1. Products of conception are definitively identified/seen, **OR**
        2. An earlier ultrasound confidently documented an intrauterine pregnancy, followed by a repeat scan demonstrating an empty cavity.
### 2. Serial Quantitative Serum $\beta$-hCG
- **Indication:** Mandatory when the diagnosis is unclear—specifically when there is no prior ultrasound confirming an intrauterine pregnancy and no confirmed products of conception to differentiate a complete miscarriage from an **ectopic pregnancy**.
- **Expected Pattern in Complete Miscarriage:**
    - Serum $\beta$-hCG levels **drop rapidly**.
    - A **50% decline over 48 hours** (half-life **< 1.4 days**) is characteristic of a completed abortion and is rarely associated with ectopic pregnancy.
- **Monitoring:** Serial serum $\beta$-hCG titers should be obtained **weekly until negative** (nonpregnant levels) to ensure an ectopic pregnancy has not been missed.
### 3. Routine Blood Tests
- **Hemoglobin and Hematocrit:** To evaluate the degree of blood loss and screen for anemia.
- **ABO and Rh Typing:** Essential to identify Rh-negative women requiring Anti-D prophylaxis.
- **Serology:** Screen for syphilis and HIV if not recently performed during antenatal care.

> [!warning] Diagram Alert
> Flowchart depicting the diagnostic algorithm for a patient presenting with bleeding in early pregnancy, differentiating between incomplete, inevitable, and complete miscarriage based on the status of the cervical os and USG findings
### Ectopic Pregnancy (Crucial Differential)
- Must be actively excluded whenever an empty uterine cavity is seen on TVS without prior confirmation of an intrauterine gestation.
- Unlike the rapid **50% fall over 48 hours** seen in complete miscarriage, ectopic pregnancies demonstrate a **plateau** (doubling time > 7 days or half-life > 7 days) or a **subnormal rise** (< 50% over 48 hours).
- A sloughed **decidual cast** passed in ectopic pregnancy can closely mimic a collapsed gestational sac.
## Management
### 1. Conservative Management (Primary Approach)
- **No Surgical Intervention Required:** Once complete expulsion is confirmed clinically and/or sonographically, **no active intervention or uterine evacuation is required**.
- **Role of Evacuation:** Uterine curettage/evacuation is performed **only** if transvaginal sonography demonstrates that the uterine cavity is _not_ empty (i.e., retained products are present).
- **Uterotonics:** An **oral uterotonic** may be prescribed for **24–48 hours**.
- **Reassurance:** Reassure the patient that the products have been completely expelled and that she is not responsible for the pregnancy loss.
### 2. Anti-D Immunoglobulin Prophylaxis (Rh-Negative Non-Immunized Women)
- **General Rule:** Alloimmunization occurs in roughly **2%** of spontaneous miscarriages without prophylaxis. Standard dosing within **72 hours** is **50 µg IM** for early miscarriage ($\le 12$ weeks; or **300 µg IM** if 50 µg is unavailable) and **100 µg to 300 µg IM** for late miscarriage ($> 12$ weeks).
- **Specific Nuance for Complete Miscarriage:** Anti-D immunoglobulin **may not be required** in a **complete miscarriage occurring before 12 weeks of gestation where no instrumentation has been performed**. However, whenever there is any clinical doubt regarding whether to administer it, it is always safer to give Anti-D prophylaxis.
### 3. Post-Miscarriage Instructions and Follow-Up
- **Activity and Pelvic Rest:** Restrict strenuous physical activity and **avoid sexual intercourse for 2 weeks**.
- **Nutritional Support:** Prescribe **iron supplementation for 4–12 weeks**.
- **Clinical Review:** Schedule a follow-up review after **4–6 weeks** (and weekly $\beta$-hCG monitoring until negative if prior intrauterine pregnancy was not confirmed).
- **Contraception:** Provide contraceptive counseling; **intrauterine devices (IUDs)** may be inserted or **oral contraceptives** initiated **4 weeks** after the miscarriage.
- **Future Pregnancy Planning:** Advise waiting an interval of **2–3 months** before attempting the next pregnancy.
- **Emotional Support:** Provide psychological counseling and emotional support to all women following pregnancy loss.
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
