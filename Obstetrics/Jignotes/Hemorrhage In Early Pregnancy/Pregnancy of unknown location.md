---
status: pending
tags: []
subject: Obstetrics
topic: Hemorrhage In Early Pregnancy
up: 112
---
# Pregnancy of unknown location

### Definition
A Pregnancy of unknown location (PUL) is a descriptive classification used when a woman has a positive pregnancy test (presence of beta human chorionic gonadotropin or b-hCG in the blood or urine), but neither an intrauterine pregnancy nor an extrauterine pregnancy is visualized on transvaginal sonography (TVS). 

### Differential Diagnosis
The three main possibilities for a patient presenting with a PUL include:
1. **Early viable intrauterine pregnancy (IUP)**: The pregnancy is simply too early in its development to be visualized on imaging.
2. **Failed pregnancy (Miscarriage/Abortion)**: An intrauterine gestation that has ceased developing or has already been completely expelled.
3. **[[Ectopic pregnancy]]**: The pregnancy has implanted outside the uterine cavity but is currently too small to be identified on an ultrasound scan.

### Diagnostic Evaluation
The clinical evaluation of a PUL relies heavily on the correlation between quantitative serum b-hCG levels and transvaginal sonography findings.

#### The Discriminatory Zone
The discriminatory zone is the threshold level of serum b-hCG above which a normal intrauterine gestational sac should be reliably visualized on TVS.
* Typically, this value is established between 1,500 and 2,000 mIU/mL for transvaginal ultrasound, although it may vary slightly by institution.
* If the b-hCG level is greater than the discriminatory cut-off value and the uterine cavity is empty (or only shows a pseudogestational sac), the condition must be considered an ectopic pregnancy until proven otherwise.
#### Serial b-hCG Monitoring
If the initial b-hCG level is below the discriminatory zone, serial quantitative b-hCG testing (usually every 48 hours) is employed to assess the trend of the hormone:
* **Appropriate Rise**: A robust increase in 48 hours is highly suggestive of a viable intrauterine pregnancy.
* **Plateau or Suboptimal Rise**: Suggests an abnormal gestation, raising high clinical suspicion for an ectopic pregnancy.
* **Falling Levels**: Indicates a failing pregnancy (either a resolving ectopic pregnancy or a spontaneous miscarriage).

> [!warning] Diagram Alert
> flowchart detailing the algorithm for evaluating a patient with a pregnancy of unknown location based on serum b-hCG trends and transvaginal sonography results

### Clinical Management
Management of a PUL depends on the patient's hemodynamic stability, the trend of the b-hCG levels, and the definitive diagnosis once it is established.

#### Hemodynamically Unstable Patient
* Requires immediate resuscitation with intravenous fluids and [[Cross Matching and Principles of Blood Transfusion|blood transfusion]] if necessary.
* An immediate [[Septic Abortion#Laparotomy|laparotomy]] or laparoscopy is indicated to locate and surgically manage a presumed ruptured ectopic pregnancy.

#### Hemodynamically Stable Patient
1. **Dilatation and Curettage (D&C)**:
   * Used as a definitive diagnostic tool when the b-hCG level is above the discriminatory zone but no pregnancy is seen, or if the levels are plateauing.
   * **If chorionic villi are present** in the curettings: This confirms a failed intrauterine pregnancy (miscarriage).
   * **If chorionic villi are absent** in the curettings: This confirms the diagnosis of an ectopic pregnancy, and specific treatment must be initiated immediately.
2. **Medical Management**:
   * Administration of [[methotrexate]] (a folic acid antagonist) is the medical treatment of choice for a confirmed or highly suspected [[unruptured ectopic pregnancy]].
   * **Prerequisites for methotrexate**: Hemodynamic stability, no evidence of acute intra-abdominal bleeding, ectopic mass size usually < 4 cm, absent fetal cardiac activity, and patient compliance for follow-up.
3. **Surgical Management**:
   * Laparoscopy is the preferred surgical route for stable patients.
   * Procedures include salpingostomy (preserving the affected fallopian tube) or salpingectomy (removing the tube completely), depending on the extent of tubal damage and the patient's desire for future fertility.
4. **Expectant Management**:
   * Can be opted for if the b-hCG levels are consistently falling and the patient remains completely asymptomatic, suggesting spontaneous resolution.
   * Close follow-up is mandatory until the b-hCG becomes undetectable.

### Summary of Clinical Scenarios

| b-hCG Trend | Ultrasound Findings | Probable Diagnosis | Next Step in Management |
| :--- | :--- | :--- | :--- |
| Rising appropriately | Empty uterus | Early intrauterine pregnancy | Repeat TVS when b-hCG reaches discriminatory zone |
| Plateau / Suboptimal rise | Empty uterus | Ectopic pregnancy or Failed IUP | [[Dilatation and curettage]] or Medical management |
| Falling | Empty uterus | Failed pregnancy | Expectant management with serial b-hCG monitoring |
| Above discriminatory zone | Empty uterus | Ectopic pregnancy (until proven otherwise) | Diagnostic Dilatation and curettage or Medical management / [[Surgical management]] |

### Mnemonic for Evaluating PUL: T-H-E S-A-C
* **T** - **T**ransvaginal ultrasound is the first imaging step
* **H** - **H**emodynamic stability must be assessed immediately
* **E** - **E**valuate symptoms (pain, vaginal bleeding)
* **S** - **S**erial b-hCG measurements (every 48 hours)
* **A** - **A**bove or below the discriminatory zone
* **C** - **C**urettage (D&C) if the diagnosis remains unclear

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
