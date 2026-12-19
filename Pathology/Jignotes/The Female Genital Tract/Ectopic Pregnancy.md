---
status: pending
tags: []
subject: Pathology
topic: The Female Genital Tract
up: 827
---

# Ectopic Pregnancy

Ectopic pregnancy refers to the implantation of a [[blastocyst]] at any site other than the normal uterine cavity. It constitutes a critical medical emergency in obstetrical pathology. 

#### Epidemiology and Location
* The most common site for an ectopic pregnancy is the fallopian tube, accounting for over 95% of the cases.
* It represents a leading cause of maternal death during the first trimester, primarily due to the severe risk of tubal rupture and subsequent hemorrhage.

#### Gross Morphology and Pathological Findings
> [!warning] Diagram Alert
> Gross surgical specimen or illustration of a fallopian tube with a localized, dilated, hemorrhagic bulging area representing a tubal ectopic pregnancy
* Grossly, the affected segment of the fallopian tube is typically dilated in the middle.
* The tubal lumen contains dark tan, haemorrhagic, and friable gestational tissue.
* This tissue mass generally comprises the gestational sac, the developing [[Human Chorionic Gonadotropin|fetus]], and the placenta.
* Rarely, [[gestational trophoblastic disease]] can develop at the site of an ectopic pregnancy.

#### Clinical Diagnosis and Laboratory Testing
Early diagnosis is absolutely essential to prevent fatal complications and to protect the patient's future fertility. The diagnosis is predominantly established using a combination of [[ultrasonography]] and quantitative estimation of the beta-subunit of human chorionic gonadotropin.

* **Human chorionic gonadotropin (hCG) Kinetics:**
  * In a normal intrauterine pregnancy, the hCG titer rapidly rises, doubling every 2 days during the first 40 days of gestation.
  * If the hCG rise is abnormally slow, an unviable pregnancy must be suspected, pointing to either an ectopic pregnancy or an abnormal intrauterine pregnancy.
  
* **Ultrasonography (USG) Correlation:**
  * Transabdominal ultrasonography can typically detect a gestational sac at 6 weeks after the last menstrual period, correlating to a serum beta-hCG level of >6500 mIU/mL.
  * Transvaginal ultrasonography is far more sensitive, detecting an ectopic pregnancy roughly 1 week earlier than the abdominal route. 
  * Normally, an intrauterine gestational sac should be distinctly visualized on transvaginal ultrasound when hCG levels reach between 1000–1500 mIU/mL.
  * If no gestational sac is visualized in the uterus while the beta-hCG level is >1500 mIU/mL, an ectopic pregnancy is highly probable.

| Diagnostic Parameter | Normal Intrauterine Pregnancy | Ectopic Pregnancy |
| :--- | :--- | :--- |
| **Serial beta-hCG Levels** | Titers double every 2 days | Abnormally slow rise |
| **Transvaginal ultrasound** | Sac visible at hCG > 1000–1500 mIU/mL | No intrauterine sac visible at hCG > 1500 mIU/mL |

#### Complications and Management
* **Complications:** If left undiagnosed, a tubal ectopic pregnancy will likely progress to tubal rupture, leading to massive intraperitoneal hemorrhage and potential maternal mortality. It is also a significant risk factor for future infertility.
* **Medical Management:** Early diagnosis provides the option for non-surgical administration of intramuscular [[methotrexate]], which causes dissolution of the conceptus. This approach drastically improves the chances of preserving the patient's future fertility.
* **Surgical Management:** Surgical intervention may be required if rupture occurs or medical management fails. Patients with a history of [[pelvic inflammatory disease]] or prior ectopic pregnancy may require evaluation and management via diagnostic laparoscopy.
* **Post-treatment Follow-up:** Serial measurements of hCG are strictly necessary after surgical removal or medical treatment to detect the persistence of any remaining trophoblastic tissue.

#### Mnemonic for Ectopic Pregnancy Profile
> **ECTOPIC**
> **E**mpty uterus on transvaginal ultrasonography
> **C**onceptus dissolves with intramuscular methotrexate
> **T**ubal location is the most common (>95% of cases)
> **O**bserve for an abnormally slow beta-hCG rise
> **P**otential for maternal death due to hemorrhage
> **I**mplantation at a site other than the uterine cavity
> **C**ontains dark tan, friable gestational tissue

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
