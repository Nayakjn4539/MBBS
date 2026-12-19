---
status: pending
tags: []
subject: Dermatology
topic: Pigmentary Disorders
up: 219
---

# Acanthosis Nigricans

### Definition and Morphology
Acanthosis nigricans is a common pigmentary and textural disorder characterized by symmetric, velvety, hyperpigmented plaques. The color of the patches typically ranges from grayish to brownish or black. 

> [!warning] Diagram Alert
> clinical photograph of the axilla demonstrating velvety hyperpigmented plaques with a feathered edge and adjacent skin tags

**Key morphological features:**
*   **Primary Lesion:** Velvety thickening of the skin with a feathered edge.
*   **Associated Findings:** Frequently accompanied by multiple acrochordons ([[Fibroepithelial Polyps|skin tags]]) in the affected regions.
*   **Sites of Predilection:** Tends to affect flexural and intertriginous areas. Most common locations include the neck (sides and back), axillae, groin, inner aspects of the thighs, and inframammary folds. Less commonly, it can be found on the extensor surfaces of elbows and knees, dorsal joints of the hands, umbilicus, and anus.

### Epidemiology
There is a clear racial and ethnic predisposition for developing acanthosis nigricans. It is highly prevalent in Native Americans, followed closely by African Americans and Hispanics, with incidence rates significantly higher than in Caucasians.

### Classification and Etiology
Acanthosis nigricans can be classified into several distinct variants based on the underlying etiology. 

| Classification Type | Key Characteristics and Associations |
| :--- | :--- |
| **Type III / Benign-Acquired (Obesity & Endocrine)** | The most common variety. Strongly associated with obesity (formerly called pseudoacanthosis nigricans) and [[Metabolic Syndrome\|insulin resistance]] states. Associated endocrinopathies include [[Type 2 diabetes mellitus]], [[Polycystic Ovarian Syndrome\|polycystic ovary syndrome]] (PCOS), [[Acromegaly]], and Type B insulin resistance syndrome. |
| **Type I (Malignant Acanthosis Nigricans)** | A rare but critical paraneoplastic variant. Most cases are associated with an underlying [[adenocarcinoma]] (up to 60% involve [[gastric adenocarcinoma]]). Also seen with cancers of the lung, breast, gallbladder, pancreas, and colon. |
| **Drug-Induced** | Caused by medications that promote hyperinsulinemia or alter metabolism. Common culprits include nicotinic acid, systemic glucocorticoids, diethylstilbestrol, [[oral contraceptive pills]] (OCPs), [[growth hormone]], and [[testosterone]]. |
| **Genetic / Syndromic** | Associated with fibroblast growth factor receptor (FGFR) defects such as Crouzon syndrome, Beare-Stevenson cutis gyrata syndrome, and thanatophoric dysplasia. Other associated syndromes include Bloom syndrome, Costello syndrome, [[Wilson's disease]], and [[Down syndrome]]. |

### Malignant Acanthosis Nigricans (Type I) vs. Benign Variants
Differentiating malignant from benign variants is crucial for early cancer detection. Malignant acanthosis nigricans generally presents with a more sudden onset and explosive spread.

**Red Flags for Malignancy:**
*   Non-obese male patients over the age of 40.
*   Extensive involvement spreading to atypical areas (e.g., areolae, conjunctivae, lips, and buccal mucosa).
*   Presence of rugose hypertrophy and pronounced tripe palms (thickened, velvety texture of the palmar surfaces).
*   Accompanied by severe pruritus (itching).

> **Mnemonic for Malignant Acanthosis Nigricans Features: "MALIGNANT"**
> *   **M**ucosal involvement (lips, oral cavity)
> *   **A**brupt onset
> *   **L**esions on palms/soles (tripe palms)
> *   **I**tching (severe pruritus)
> *   **G**astric cancer (most common association)
> *   **N**on-obese patients
> *   **A**dults (age > 40)
> *   **N**umerous expanding lesions
> *   **T**umor association (usually adenocarcinoma)

### Diagnostic Workup
The diagnosis is primarily clinical, but a thorough systemic evaluation is mandatory to identify the underlying cause. 

1.  **Metabolic Screening:** Because insulin resistance is the most common driver, evaluate for [[metabolic syndrome]] and [[diabetes mellitus]].
    *   Fasting plasma glucose and [[insulin]] levels (to calculate glucose-to-insulin ratio).
    *   Hemoglobin A1c.
    *   [[Lipid Metabolism And Transport|Lipid profile]].
    *   [[Alanine transaminase]] (ALT) to evaluate for associated fatty liver disease.
    *   Blood pressure and body weight/BMI assessment.
2.  **Malignancy Screening:** If the patient is older, non-obese, or exhibits any red flags (rapid onset, mucosal involvement, tripe palms), a rigorous workup for internal malignancies (especially gastrointestinal endoscopy) is indicated.
3.  **Medication Review:** Review all current medications to rule out drug-induced variants.

### Management
Treatment is inherently difficult as the primary focus must be directed at correcting the underlying systemic disease.

*   **Treatment of Underlying Cause:**
    *   Weight reduction and lifestyle modifications for obesity-associated cases.
    *   Medical control of insulin resistance utilizing drugs like [[Anti-Diabetic Drugs|metformin]].
    *   Discontinuation of offending medications.
    *   Surgical resection or chemotherapy for underlying malignancy in Type I disease.
*   **Topical Therapies:** Usually yield unsatisfactory results but can provide cosmetic improvement.
    *   Topical retinoids (e.g., [[tretinoin]] cream).
    *   [[Keratolytics]] such as salicylic acid and urea.
    *   Topical calcipotriol.
*   **Systemic Therapies & Procedures:**
    *   Oral retinoids such as etretinate.
    *   Laser ablation therapy using carbon dioxide laser (CO2) or long-pulsed alexandrite laser for resistant plaques.
    *   Dietary supplementation with fish oil has shown benefit in some cases.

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
