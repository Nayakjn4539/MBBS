---
status: Exam
tags: []
subject: Community medicine - kpark
topic: Screening For Disease
up: 32.1
Date: 2026-07-28
Time: 00:26
video link:
---
# Screening for Disease

Screening is defined as the active search for unrecognized disease or defect by means of rapidly applied tests, examinations, or other procedures in apparently healthy individuals. It is considered a preventive care function and serves to sort out apparently healthy people from those who probably have the disease, bringing the latter under medical supervision.

## Types of Screening

### Based on Preventive Goals

Screening can be classified based on the primary beneficiary of the screening program.

| Type of Screening                      | Definition                                                                                                                   | Essential Purpose                       | Request for Screening                                   | Examples                                                                                                                                         |
| -------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------- | --------------------------------------- | ------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Prescriptive Screening**             | The presumptive identification of unrecognized disease where people are screened primarily for their own individual benefit. | Case detection.<br>Secondary prevention | No specific request; initiated by healthcare providers. | Neonatal screening for congenital anomalies, Pap smear for cervical cancer, Urine for sugar. <br><br>                                            |
| **Prospective / Predictive Screening** | The examination of people primarily for the benefit of others to prevent the spread of disease.                              | Disease control.<br>Primary prevention  | Specific request from an authority.                     | Screening of immigrants for infectious diseases (TB, syphilis), HIV screening among sex workers or blood donors, COVID-19 screening at airports. |

### Based on Population Screened
Screening strategies vary widely based on how the target population is selected.

| Type of Screening                          | Definition                                                                                                                              | Examples                                                                                                                                                                                        |
| ------------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Mass Screening**                         | Screening of a whole population or a major sub-group, irrespective of the particular risk an individual may run.                        | Tuberculosis screening, Phenylketonuria (PKU) screening among newborns.                                                                                                                         |
| **High-risk / Selective Screening**        | Screening applied selectively to high-risk groups defined by epidemiological research. It is the most productive and economical method. | Cancer cervix screening in lower socioeconomic groups, HIV screening in truck drivers or sex workers, serum cholesterol testing in individuals with a family history of coronary heart disease. |
| **Multiphasic Screening**                  | The application of two or more screening tests in combination to a large number of people at one time.                                  | Chemical and haematological tests on blood and urine, lung function assessment, audiometry, and visual acuity measured together rapidly.                                                        |
| **Multipurpose Screening**                 | Application of two or more tests at one time, to detect a larger number of diseases.                                                    | Military use of physical, ocular, audiometric, and laboratory tests together to detect diabetes, hypertension, or bleeding disorders.                                                           |
| **Opportunistic Screening (Case Finding)** | Screening a patient who reports to the health system for some other, unrelated purpose.                                                 | Diabetes screening in a 40-year-old male reporting to a medicine clinic for a different ailment.                                                                                                |
| **Targeted Screening**                     | Screening of groups with specific exposures, most often utilized in occupational health settings.                                       | Coproporphyrin in urine (CPU) screening in lead battery factory workers.                                                                                                                        |
| **Proactive / Systematic Screening**       | Regular periodic invitation to members of a high-risk group for screening.                                                              | Coronary heart disease (CHD) screening every 2 years in persons aged 40 years and above.                                                                                                        |

## Screening Timeline

The natural history of a disease features several critical points that define the window of opportunity for screening programs:

1. **Disease Onset:** The initial biological onset of the disease.
2. **First Possible Point of Detection:** The earliest point in time at which a screening test can detect the biological manifestations of the disease.
3. **Final Critical Diagnosis (Critical Point):** The point beyond which treatment is unsuccessful, less effective, or permanent damage occurs.
4. **Usual Time of Diagnosis:** The time when the disease is normally diagnosed due to the appearance of clinical signs and symptoms.

### Important Time Intervals

- **Screening Time:** The time gap between the _first possible point of detection_ and the _final critical diagnosis_. A disease is most suitable for screening if this time lag is sufficiently long.
- **Lead Time:** The advantage gained by screening, defined as the period between diagnosis by early detection (screening) and diagnosis by other conventional means (symptom presentation). Lead time allows for the earlier initiation of treatment, leading to improved survival and prognosis.

### Biases in Screening Evaluation

When evaluating the effectiveness of screening programs, specific biases must be considered:

- **Lead Time Bias:** The apparent gain in survival time among screened individuals compared to unscreened individuals, simply because the disease was detected earlier, even if the actual progression of the disease and age at death remained unchanged.
- **Length Time Bias:** Screening programs tend to disproportionately pick up individuals suffering from indolent or chronic, slowly progressing forms of a disease compared to those with acute, rapidly progressing variants.

## Criteria for Screening
Before a screening program is initiated, it must be ethically, scientifically, and financially justified. The disease and the test must satisfy specific guidelines, often based on WHO/Wilson's Criteria.

### Criteria for the Disease
- **Public Health Importance:** The condition should be an important health problem with a relatively high prevalence.
- **Latent Stage:** There must be a recognizable latent or early asymptomatic stage.
- **Natural History:** The natural history of the condition, from latent to declared disease, should be adequately understood so that the point of irreversibility is known.
- **Effective Treatment:** There must be an effective treatment available for the disease.
- **Facilities:** Facilities for diagnosis and treatment should be available.
- **Evidence of Benefit:** There must be good evidence that early detection and treatment reduces morbidity and mortality, and the expected benefits must exceed the risks and costs.
- **Policy on Treatment:** There should be an agreed-upon policy concerning whom to treat as patients (e.g., establishing cut-offs for borderline diabetes or hypertension).
- **Continuous Process:** Case-finding should be a continuous process, not just a "once and for all" project.

### Criteria for the Screening Test

- **Acceptability:** The test should be acceptable to the target population. Tests that are overly painful, discomforting, or embarrassing are generally unsuitable for mass campaigns.
- **Repeatability (Reliability/Precision):** The test must yield consistent and reproducible results when repeated on the same individual under the same conditions. This requires minimizing intra-observer and inter-observer variations, biological variations, and technical errors.
- **Validity (Accuracy):** The test must accurately measure what it purports to measure, successfully distinguishing those who have the disease from those who do not. Validity is primarily expressed through two components:
    - **Sensitivity:** The ability of the test to correctly identify all those who have the disease (True Positives).
    - **Specificity:** The ability of the test to correctly identify all those who do not have the disease (True Negatives).
- **Logistics:** The test should be simple, safe, rapid, and relatively inexpensive.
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
