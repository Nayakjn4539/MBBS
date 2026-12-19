---
status: pending
tags: []
subject: Pharmacology
topic: Estrogens, Progestins And Contraceptives
up: 300
---

# Adverse effcets of Estrogens

### Adverse Effects of Estrogens

#### 1. Common and Mild Adverse Effects
These are the most frequently encountered side effects, particularly during the initial months of therapy:
*   **Gastrointestinal:** Nausea and [[Vomiting]] are very common.
*   **Breast:** Breast Tenderness, enlargement, and fullness.
*   **Neurological:** Headache and exacerbation of [[Migraine]].
*   **Fluid Balance:** Salt and Fluid Retention leading to Peripheral Edema and weight gain.
*   **Gynecological:** Irregular Vaginal Bleeding, spotting, or altered vaginal discharge.

#### 2. Cardiovascular and Thromboembolic Effects
Cardiovascular complications are among the most severe adverse effects, especially in women over the age of 35 who smoke.
*   **Thromboembolism:** [[Estrogens]] increase the hepatic synthesis of clotting factors, significantly elevating the risk of [[Deep Vein Thrombosis]] and Pulmonary Embolism.
*   **Arterial Events:** Increased risk of Myocardial Infarction and [[Stroke and Rheumatic Heart Disease|Stroke]] (both Ischemic Stroke and Hemorrhagic Stroke).
*   **[[Cardiovascular Diseases|Hypertension]]:** Estrogens can elevate [[Blood Pressure]] in a subset of patients.

> [!warning] Diagram Alert
> Flowchart showing estrogen-induced increase in hepatic synthesis of clotting factors leading to thromboembolism

#### 3. Carcinogenic Risks
Long-term exposure to Estrogens is associated with an altered risk profile for various malignancies:
*   **[[Endometrial Cancer]]:** Unopposed estrogen therapy (without a Progestin) causes [[Endometrial Hyperplasia]] and significantly increases the risk of Endometrial Carcinoma in women with an intact [[Uterus]].
*   **[[Breast Cancer]]:** Prolonged use of estrogen-containing [[Hormone Replacement Therapy]] may slightly increase the risk of developing Breast Cancer.
*   **[[Hysterectomy|Cervical Cancer]]:** Incidence may be increased, partly because users of hormonal contraceptives might be less likely to use barrier methods, thereby increasing exposure to [[Human Papilloma Virus|Human Papillomavirus]].
*   *Note on Benefits:* Combination [[Oral Contraceptives]] are paradoxically associated with a *decreased* risk of [[Ovarian Cancer]] and Endometrial Cancer.

#### 4. Hepatic and Gastrointestinal Effects
*   **Liver Tumors:** Associated with the development of [[Hepatocellular Adenoma]] (a benign liver tumor).
*   **Biliary System:** Increased cholesterol excretion into bile can lead to Gallbladder Disease and [[Cholelithiasis]] (gallstones).

#### 5. Metabolic and Endocrine Effects
*   **Lipid Metabolism:** While Estrogens generally improve lipid profiles (increase HDL, decrease LDL), they can cause a significant increase in serum [[Triglycerides]].
*   **Carbohydrate Metabolism:** May cause a slight decrease in Glucose Tolerance and Insulin Sensitivity.

---

### Mnemonic to Remember Adverse Effects
**THROMBOSIS**
*   **T** - Thromboembolism
*   **H** - Headache / Hypertension
*   **R** - Retention of fluid (Peripheral Edema)
*   **O** - Oncology risks (Endometrial Cancer, Breast Cancer)
*   **M** - Myocardial Infarction
*   **B** - Breast Tenderness / Bleeding (irregular)
*   **O** - Obstructed gallbladder (Cholelithiasis)
*   **S** - Stroke
*   **I** - Intolerance (Nausea, Vomiting)
*   **S** - Smoking amplifies cardiovascular risks

---

### Contraindications
Due to the adverse effect profile, the use of Estrogens is strictly contraindicated in specific populations.

| Condition | Rationale |
| :--- | :--- |
| History of Thromboembolic Disease | Increased risk of recurrent Deep Vein Thrombosis or Pulmonary Embolism. |
| Estrogen-dependent Neoplasms | Can stimulate growth of Breast Cancer or Endometrial Cancer. |
| Undiagnosed Vaginal Bleeding | May mask an underlying Malignancy. |
| Active [[Chronic Liver Disease\|Liver Disease]] | Impaired metabolism of the drug; risk of worsening liver function. |
| Smokers over 35 years of age | Synergistic increase in the risk of Myocardial Infarction and Stroke. |
| Pregnancy | Potential risks to fetal development. |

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
