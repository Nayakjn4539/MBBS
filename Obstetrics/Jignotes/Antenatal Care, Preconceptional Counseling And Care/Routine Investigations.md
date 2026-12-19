---
status: pending
tags: []
subject: Obstetrics
topic: Antenatal Care, Preconceptional Counseling And Care
up: 69
---
# Routine Investigations
### Routine Investigations in Antenatal Care
During the course of [[antenatal care]], a comprehensive panel of laboratory and imaging investigations is performed to ensure maternal and fetal well-being, establish baselines, and detect potential complications early in the pregnancy. 
#### 1. Hematological Investigations
*   **Hemoglobin estimation and [[Dengue Syndrome|Hematocrit]]**: Essential to establish a baseline and rule out anemia in pregnancy. It is usually checked at the first visit and repeated in the third trimester.
*   **Blood group determination**: Ascertaining the ABO blood group and Rh factor. 
*   **Antibody screen**: An indirect Coombs test is performed, particularly for Rh-negative women, to detect Rh isoimmunization or other atypical red cell antibodies.
#### 2. Biochemical and Metabolic Screening
*   **Blood sugar**: A random blood glucose test is often taken at the first visit to rule out overt diabetes.
*   **[[Glucose Tolerance Tests|Glucose tolerance test]]**: Typically performed between 24 and 28 weeks of gestation to screen for gestational diabetes mellitus. 
#### 3. Urine Analysis
*   **Routine urine test**: The urine is analyzed at the first visit and subsequent visits for the presence of urine proteins (screening for [[preeclampsia]]), urine glucose (screening for diabetes), and pus cells. 
*   **Urine culture**: A midstream clean-catch sample is cultured to detect asymptomatic bacteriuria, which if left untreated, can progress to [[pyelonephritis]].
#### 4. Serological and Infectious Disease Screening
*   **Syphilis serology**: Utilizing a [[Syphilis|VDRL test]] or rapid plasma reagin (RPR) test to prevent congenital syphilis.
*   **HIV screening**: A rapid HIV test or ELISA is universally recommended using an "opt-out" approach after proper pretest counseling.
*   **Hepatitis B serology**: Screening for the hepatitis B surface antigen (HBsAg) to prevent perinatal transmission.
*   **Rubella serology**: To assess maternal immunity against the [[rubella virus]].
*   **Gonococcal screening and Chlamydial screening**: Cervical swabs or urine tests to detect [[Neisseria gonorrhoeae]] and [[Chlamydia trachomatis]].
*   **Group B streptococcus culture**: Vagino-rectal swabs are generally taken later in pregnancy (around 35–37 weeks).
*   **Tuberculosis screening**: Performed only in high-risk patients or endemic areas.
#### 5. Gynecological Screening
*   **Pap smear screening**: A cervical cytology test is performed during the initial pelvic examination to screen for [[cervical intraepithelial neoplasia]] and [[Carcinoma of Cervix|cervical cancer]].
#### 6. Genetic and Fetal Screening
*   **Fetal aneuploidy screening**: Offered in the first or second trimester (e.g., dual marker, triple screen, or cell-free fetal DNA) to assess the risk of chromosomal anomalies like [[Down syndrome]].
*   **Neural-tube defect screening**: Conducted via maternal serum alpha-fetoprotein (MSAFP) estimation between 15 and 20 weeks.
*   **Cystic fibrosis screening**: Carrier screening offered to high-risk populations.
#### 7. Imaging Studies
*   **Obstetric ultrasound**: An early scan is used for confirmation of viability, establishing accurate gestational age, and determining chorionicity in multiple gestations. A detailed anatomical survey (Level II scan) is subsequently done around 18-20 weeks to detect structural fetal anomalies.

> [!warning] Diagram Alert
> flowchart showing the timeline and sequence of routine antenatal investigations distributed across the first, second, and third trimesters

### Summary of Recommended Antenatal Laboratory Tests

| Category | Investigation | Primary Purpose |
| :--- | :--- | :--- |
| **Hematology** | Hemoglobin estimation, Hematocrit | Detect maternal anemia |
| **Blood Banking** | ABO blood group, Rh typing, Antibody screen | Detect Rh incompatibility |
| **Biochemistry** | Random blood sugar, Glucose tolerance test | Screen for gestational diabetes mellitus |
| **Urine** | Microscopy, Urine culture | Detect [[proteinuria]], asymptomatic bacteriuria |
| **Infectious Diseases** | VDRL test, HIV test, [[Hepatitis B\|HBsAg]], Rubella serology | Prevent vertical transmission of infections |
| **Cytology** | Pap smear | Detect cervical dysplasia |

### Mnemonic for First Visit Antenatal Investigations
To easily remember the core routine blood and urine tests ordered at the first booking visit:
**"H**appy **B**abies **U**sually **S**ing **G**reat **P**op **S**ongs"
*   **H**ematology ([[Hemoglobin]], Hematocrit)
*   **B**lood type (ABO, Rh, Antibodies)
*   **U**rinalysis (Urine proteins, Glucose, Culture)
*   **S**erology (HIV, VDRL, HBsAg, Rubella)
*   **G**lucose (Random blood sugar)
*   **P**ap Smear
*   **S**onography (Obstetric ultrasound)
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
