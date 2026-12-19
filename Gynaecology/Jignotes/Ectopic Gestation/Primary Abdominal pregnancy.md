---
status: pending
tags: []
subject: Gynaecology
topic: Ectopic Gestation
up: 151
---

# Primary Abdominal Pregnancy

### Definition
**Primary Abdominal Pregnancy** is a rare form of [[ectopic pregnancy]] where the embryo implants directly onto the peritoneal surface within the abdominal cavity, rather than beginning in the fallopian tube and being extruded (which is termed *Secondary Abdominal Pregnancy*).

*   **Primary Implantation**: Occurs when the fertilized ovum implants directly on the abdominal organs or peritoneum.
*   **Secondary Implantation**: Occurs when a tubal pregnancy ruptures or aborts, and the conceptus re-implants in the abdominal cavity.

### Incidence and Sites
*   **Incidence**: Approximately **98%** of ectopic pregnancies are tubal. The remaining **2%** occur in sites including the abdominal cavity, ovary, or cervix.
*   **Locations**: Implantation can occur at various unexpected sites within the peritoneal cavity, including:
    *   Omentum,
    *   [[Spleen]]
    *   Liver
    *   Retroperitoneum
    *   Intramural uterine implantation (non-cesarean scar sites)

### Diagnostic Criteria
To diagnose a primary abdominal pregnancy, specific criteria (classically **Studdiford's criteria**) are often utilized to distinguish it from a secondary abdominal pregnancy:
1.  Normal [[fallopian tubes]] and [[ovaries]].
2.  Absence of a uteroplacental fistula.
3.  Pregnancy is related exclusively to the peritoneal surface early in gestation.

### Clinical Features
The clinical presentation can be variable and often diagnosis is difficult.
*   **Symptoms**:
    *   Abdominal pain and vaginal bleeding (common triad with amenorrhea).
    *   Gastrointestinal symptoms (nausea, vomiting, constipation, diarrhea) due to bowel irritation.
    *   Painful fetal movements (in later gestation).
*   **Signs**:
    *   Abdominal tenderness.
    *   **Easily palpable fetal parts**: Fetus feels "close" to the examining hand (due to lack of uterine wall).
    *   Abnormal fetal lie or malpresentation (e.g., transverse lie).
    *   Displaced cervix.
    *   **Hemodynamic instability**: If rupture or separation occurs, signs of [[hypovolemic shock]] may be present.

### Diagnosis
> [!warning] Diagram Alert
> Ultrasound image showing an empty uterus with a fetus located in the abdominal cavity separate from the uterus

*   **Ultrasonography (USG)**:
    *   **Primary imaging modality**.
    *   Findings:
        *   Empty [[uterus]].
        *   Fetus seen separate from the uterus.
        *   [[Oligohydramnios]] is a common association (lack of amniotic fluid containing membranes).
        *   Failure to see the uterine wall surrounding the fetus.
*   **Magnetic Resonance Imaging (MRI)**:
    *   Useful for evaluating complicated anatomy and placental adherence.
    *   Helps map the placental implantation site and its relationship to vital organs (bowel, large vessels) to plan surgery.
*   **Alpha-fetoprotein (AFP)**: Unexplained elevation of maternal serum AFP may be associated with abdominal pregnancy.

### Management
Management is primarily surgical due to the high risk of catastrophic hemorrhage.

#### 1. Surgical Management
*   **Laparotomy**: Preferred method for management, especially for locations like the omentum, spleen, or liver.
*   **Laparoscopic Excision**: May be considered in hemodynamically stable patients by surgeons with suitable skills, particularly for early gestations.

#### 2. Handling the Placenta
Management of the placenta is the most critical and dangerous aspect of the surgery.
*   **Assessment**: Determine the site of attachment. If attached to the omentum (as described in a clinical scenario), removal may be feasible.
*   **Removal vs. Retention**:
    *   **Removal**: If the blood supply can be safely ligated (e.g., attachment to the back of the uterus or broad ligament), the placenta is removed.
    *   **Retention in situ**: If the placenta is attached to vital structures (e.g., liver, intestines, major blood vessels), attempting removal can lead to uncontrollable hemorrhage. In these cases, the umbilical cord is ligated and cut close to the placenta, and the placenta is left inside the abdomen to resorb.
*   **Post-operative**: If the placenta is left, the patient is monitored. **Methotrexate** use to hasten resorption is controversial due to risks of rapid necrosis and sepsis.

#### 3. Medical Management (Limited Role)
*   **Methotrexate (MTX)**: Generally used for tubal, cervical, or interstitial pregnancies. Its use in abdominal pregnancy, especially advanced gestation, is debated.
*   Systemic or local injection has been described for small, unruptured ectopic pregnancies in other sites (e.g., ovarian).

### Complications
*   **Massive Hemorrhage**: Due to placental separation from non-contractile surfaces.
*   **Infection/Sepsis**: Especially if the placenta is left in situ.
*   **Disseminated Intravascular Coagulation (DIC)**.
*   **Fetal Malformations**: Due to compression (e.g., facial asymmetry, joint abnormalities).
*   **Maternal Mortality**: Significantly higher than tubal pregnancy.

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
