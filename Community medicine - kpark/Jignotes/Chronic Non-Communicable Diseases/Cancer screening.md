---
status: Exam
tags: []
subject: Community medicine - kpark
topic: Chronic Non-Communicable Diseases
up: 92.1
---

# Cancer screening

### <u>Cancer Screening</u>

Cancer screening is defined as the active search for unrecognized malignancy or pre-malignant defects in apparently healthy individuals by means of rapidly applied tests or examinations. 

The rationale for cancer screening relies on three key epidemiological observations: 
1. Malignant diseases are often preceded by a pre-malignant or *in situ* lesion for months or years, the removal of which prevents cancer development.
2. Most cancers begin as localized lesions, offering a high cure rate if caught early.
3. Approximately 75% of all cancers occur in body sites that are easily accessible for physical examination.

> [!warning] Diagram Alert
> Flowchart demonstrating the natural history of cancer (Normal epithelium -> Dysplasia -> Carcinoma in situ -> Invasive carcinoma) and the optimal window for screening intervention (Lead Time)

### <u>Methods of Cancer Screening</u>
Cancer screening programs generally employ three distinct approaches depending on the target population and resources:
*   **Mass screening by comprehensive cancer detection examination:** A rapid clinical examination covering multiple body sites performed by a physician.
*   **Mass screening at single sites:** Population-wide examinations targeting a single highly prevalent organ site, such as the uterine cervix, breast, or lung.
*   **Selective (High-Risk) screening:** Targeted examination of groups known to be at a higher epidemiological risk. Examples include screening chronic smokers for lung cancer or screening multiparous women from lower socio-economic strata for cervical cancer.

### <u>Early Warning Signs for Screening</u>
Public health education programs emphasize the early detection of cancer by teaching the community to recognize specific danger signals. 

***Mnemonic for Early Warning Signs: CAUTION***
*(Remember: Use **CAUTION** to catch cancer before it catches you!)*
*   **C** - **C**ough or hoarseness that is persistent.
*   **A** - **A** lump or hard area in the breast, testes, or elsewhere.
*   **U** - **U**nexplained loss of weight.
*   **T** - **T**hickening or change in a wart or mole.
*   **I** - **I**rregular/excessive menstrual blood loss or bleeding from any natural orifice.
*   **O** - **O**bvious persistent change in digestive and bowel habits.
*   **N** - **N**on-healing swelling or sore.

### <u>Organ-Specific Screening Modalities</u>

| Cancer Type | Primary Screening Test(s) | Key Epidemiological & Implementation Guidelines |
| :--- | :--- | :--- |
| **Cervical Cancer** | Pap Smear, VIA, VIAM, VILI, HPV DNA/mRNA testing. | Start screening at age 30 (or 25 for HIV+ women). HPV testing is highly objective and recommended every 5-10 years. In low-resource settings, visual inspection with 5% acetic acid (VIA) is cost-effective and allows for a "single-visit approach" where colposcopy and treatment are offered simultaneously. |
| **Breast Cancer** | Breast Self-Examination (BSE), Physician Palpation, Mammography. | Mammography is the most sensitive/specific tool but poses radiation risks and yields false positives; it is generally *not* recommended routinely for women under 35 unless symptomatic or at high genetic risk. BSE remains the most feasible approach for wide population coverage in developing nations. |
| **Oral Cancer** | Bimanual oral examination, Visual inspection. | Heavily targeted at high-risk groups: tobacco chewers, chronic smokers, and those with poor oral hygiene. Screening targets pre-cancerous lesions like leukoplakia and erythroplakia. |
| **Lung Cancer** | Chest X-ray, Sputum cytology. | **Not recommended** as a routine public health mass screening policy. It is expensive and has shown little potential for significantly reducing mortality compared to primary prevention (smoking cessation). |
| **Prostate Cancer** | Digital Rectal Examination (DRE), Prostate Specific Antigen (PSA). | Used for middle-aged and elderly men. Adjusting the PSA cut-off alters the sensitivity and specificity trade-off (e.g., higher cut-offs increase specificity but miss early cancers). |
| **Colorectal Cancer**| Fecal occult blood test. | If the initial Hemoccult test is positive, a second stool sample is tested before proceeding to more invasive diagnostics. |

***Mnemonic for Cervical Cancer Screening: V-I-P***
*(Treat your cervix like a **V-I-P**!)*
*   **V** - **V**IA (Visual Inspection with Acetic Acid).
*   **I** - **I**odine (VILI - Visual Inspection with Lugol's Iodine).
*   **P** - **P**ap smear / **P**CR for HPV DNA.

### <u>Clinical Relevance & Biases in Cancer Screening</u>

When implementing cancer screening at a community level, a public health physician must be aware of inherent epidemiological biases that can distort perceived survival benefits:

1.  **Lead Time Bias:** This occurs when a screening test detects a cancer earlier in its natural history (the preclinical phase) than routine clinical diagnosis would have. Because the patient's survival is measured from this earlier point of detection, survival time appears artificially prolonged, even if the actual time of death remains unchanged by treatment.
2.  **Length Bias (Length Time Bias):** Mass screening performed at a single point in time preferentially detects slow-growing, less aggressive tumors (which have a longer preclinical asymptomatic phase) over rapidly progressing variants. This artificially makes the screening program look highly successful because these indolent tumors inherently have a better prognosis.
3.  **Referral (Confounding) Bias:** Individuals who volunteer for screening programs often have different baseline characteristics (e.g., better health awareness, higher socio-economic status) than those who do not, potentially confounding the association between the screening procedure and improved mortality outcomes.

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
