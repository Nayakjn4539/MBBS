---
status: pending
tags: []
subject: Obstetrics
topic: Preterm Labor, Prom And Postmaturity
up: 157
---

# Evaluation of still Birth

### Objectives of Stillbirth Evaluation
Determining the exact cause of a stillbirth or [[Intrauterine Fetal Death]] (IUFD) is crucial for comprehensive obstetric care. It serves several vital purposes:
*   Aids in the maternal psychological adaptation and grieving process.
*   Permits accurate counseling regarding the risk of recurrence in future pregnancies.
*   Prompts targeted therapy or interventions to prevent similar outcomes in subsequent gestations.

### Antenatal Diagnosis and Imaging Evaluation
The initial evaluation begins when fetal demise is suspected clinically (e.g., loss of fetal movements, regression of pregnancy symptoms, absence of fetal heart sounds).
*   **[[Ultrasonography]]**: The most reliable and earliest diagnostic tool.
    *   Lack of fetal cardiac activity and all fetal motions over a 10-minute observation period.
    *   **Spalding sign**: Irregular overlapping of the cranial bones due to liquefaction of brain matter and softening of ligamentous structures (usually appears 7 days after death).
    *   **Robert's sign**: Appearance of gas shadows in the chambers of the heart and great vessels (may appear as early as 12 hours post-demise).
    *   Hyperflexion of the fetal spine.
    *   Presence of [[oligohydramnios]].

### Post-Delivery Evaluation of the Fetus and Placenta
A meticulous examination of the delivered fetus and placenta provides critical diagnostic clues.
*   **Morphological Examination**:
    *   Record the weight, head circumference, and length of the fetus.
    *   Record the weight of the placenta.
    *   Take frontal and profile photographs of the whole body, face, extremities, palms, and any specific abnormalities.
    *   Carefully document all findings and gross structural anomalies.
*   **Assessment of Maceration**:
    *   Maceration is an aseptic degenerative process that the dead fetus undergoes *in utero*.
    *   Blistering and peeling off of the [[epidermis]] (desquamation) is the first sign, appearing **12–24 hours** after death.
    *   The fetus becomes swollen and dusky red, followed by aseptic autolysis of ligaments and liquefaction of viscera.
*   **Fetal Autopsy**:
    *   Highly recommended to detect occult structural anomalies, internal malformations, and histological evidence of infection or hypoxia.

### Cytogenetic Evaluation (Karyotype Analysis)
Up to 5% of stillborns possess a chromosomal abnormality. Proper consent must be obtained from the parents before collecting tissue samples.
*   **Preferred Sample**:
    *   3 mL of fetal blood obtained from the umbilical cord or by cardiac puncture, placed into a sterile, heparinized tube.
*   **Alternative Samples** (if fetal blood cannot be obtained):
    *   **[[Amniotic fluid]]**: Obtained via amniocentesis at the time of prenatal diagnosis of demise (particularly valuable if delivery is not expected imminently).
    *   **Placental block**: A 1 × 1 cm block taken from below the cord insertion site on the unfixed placenta.
    *   **Umbilical cord segment**: Approximately 1.5 cm long.
    *   **Internal fetal tissue specimen**: Such as the costochondral junction or patella.
*   **Important Precautions**:
    *   Skin biopsy is **no longer recommended** as a tissue sample for cytogenetic analysis.
    *   Tissue must be washed with sterile saline and placed in lactated Ringer solution or a sterile cytogenetic medium.
    *   **Do not** place the specimen in formalin or alcohol, as these will kill the viable cells required for genetic testing.

### Maternal Laboratory Evaluation
A comprehensive maternal workup is essential to identify underlying medical, immunological, or placental pathologies that may have contributed to the fetal demise.
*   **Coagulation Profile**: To detect Disseminated Intravascular Coagulation (DIC), which can be triggered by the release of tissue thromboplastins from the dead fetus. Tests include fibrinogen level, platelet count, [[Abnormalities of Coagulation|prothrombin time]] (PT), and activated partial thromboplastin time (APTT).
*   **Detection of Fetomaternal Hemorrhage**: The Kleihauer-Betke test is performed to quantify fetal red blood cells in the maternal circulation, diagnosing massive fetomaternal bleed.
*   **Immunological and Thrombophilia Screen**:
    *   Testing for [[Antiphospholipid antibody syndrome]] (e.g., lupus anticoagulant, anticardiolipin antibodies).
    *   Screening for inherited thrombophilias if clinically indicated by obstetric history.
*   **Endocrine Evaluation**:
    *   Blood glucose testing or HbA1c to detect undiagnosed [[Diabetes Mellitus]].
    *   [[Thyroid function tests]].
*   **Infection Screen**:
    *   Testing for [[syphilis]] (VDRL/RPR).
    *   Screening for [[Congenital Malformations of Newborn#TORCH Infections|TORCH infections]] (e.g., [[Cytomegalovirus#Cytomegalovirus|Cytomegalovirus]], [[Rubella]], [[Toxoplasmosis]]) and [[Parvovirus infection|Parvovirus B19]].
*   **Blood Grouping**:
    *   Maternal ABO and Rh typing to identify Rh isoimmunization. If the mother is Rh-negative, an Indirect Coombs test should be performed, and Anti-D immunoglobulin administered if the mother is unsensitized.

### Complications of Un-evaluated / Retained Stillbirth
*   **Disseminated Intravascular Coagulation (DIC)**: The maternal risk of consumptive coagulopathy increases significantly if the dead fetus is retained for > 4 weeks.
*   **[[Puerperal Sepsis]]**: Risk of severe intrauterine infection, typically involving anaerobic organisms like *Clostridium welchii*, potentially leading to [[septic shock]].
*   **Psychological Trauma**: Severe maternal distress requiring adequate counseling, empathy, and psychiatric support.

> [!warning] Diagram Alert
> Flowchart detailing the stepwise evaluation of a stillborn infant, starting from clinical diagnosis via USG, progressing to gross examination/autopsy, cytogenetic sampling protocols, and concluding with maternal laboratory investigations.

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
