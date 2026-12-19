---
status: pending
tags: []
subject: Surgery
topic: Transplant-Liver
up: 450.1
Date: 2026-07-01
Time: 12:31
video link:
---
# Model for End-Stage Liver Disease (MELD) Scale
## Overview and Purpose
The Model for End-Stage Liver Disease (MELD) scoring system was prospectively derived to objectively predict the prognosis of patients suffering from end-stage chronic liver disease and portal hypertension. It was developed by Dr. Patrick Kamath and his colleagues.

Because it relies purely on objective laboratory values, the MELD scale has largely replaced the older Child-Turcotte-Pugh (CTP) score for prioritizing patients on liver transplantation waiting lists. It eliminates the subjective variability inherent in the CTP system, which relies on clinician estimations of ascites and hepatic encephalopathy.
## Components of the MELD Score

The classic MELD score utilizes three readily available laboratory parameters.

_Easy-to-remember mnemonic:_ To get a liver transplant, you need a **BIC** pen!

- **B**ilirubin (Serum total bilirubin)
- **I**NR (International Normalized Ratio of prothrombin time)
- **C**reatinine (Serum creatinine)

## MELD Calculation Formula

The MELD scale is a continuous mathematical model, with 34 distinct levels ranging between 6 and 40. Any calculated score above 40 is automatically capped at 40.

The original equation used to calculate the MELD score is:

$$ MELD = 3.78 \times \log_e(\text{Bilirubin}) + 11.2 \times \log_e(\text{INR}) + 9.57 \times \log_e(\text{Creatinine}) + 6.43 $$

_Clinical Calculation Rules:_

- Serum creatinine is included in the formula because renal function is a heavily validated, independent predictor of survival in patients with liver disease.
- For adult patients who are undergoing dialysis twice a week, the serum creatinine value plugged into the equation is automatically set to 4.0 mg/dL (or 4.0 mg/100 mL).

## Clinical Interpretation and Mortality Prediction

The MELD score is an excellent predictor of short-term mortality and operative risk.

### Surgical/Operative Mortality

MELD scores directly correlate with the risk of operative mortality in patients with chronic liver disease:

- There is a 1% increase in mortality for each MELD point up to a score of 20.
- For MELD scores $> 20$, mortality increases by an additional 2% per point.

### One-Year Survival Rates

The prognosis drops significantly as the MELD score increases. The 1-year survival predictions based on MELD ranges are detailed below:

|MELD Score|1-Year Survival (No Complications)|1-Year Survival (With Complications*)|
|---|---|---|
|< 9|97%|90%|
|10–19|90%|85%|
|20–29|70%|65%|
|30–39|70%|50%|

_*Complications are defined as the presence of ascites, hepatic encephalopathy, or variceal bleeding_.

## Organ Allocation and Liver Transplantation

In the United States, the United Network for Organ Sharing (UNOS) uses the MELD score to allocate available deceased-donor livers based on recipient urgency.

- Patients with the highest MELD scores generally receive the highest priority.
- Donor organs usually do not become available to candidates unless their MELD score exceeds 20.
- UNOS policy allocates donor organs to candidates with MELD scores $> 15$ within their local/regional procurement organization before offering them to patients with scores $< 15$, as data showed patients with scores $< 15$ actually had higher post-transplantation mortality rates than if they had simply remained on the waiting list.

### Disease-Specific MELD Exceptions

Because standard MELD lab values do not always adequately reflect the mortality risk or the rapid progression of certain diseases, specific conditions are granted extra "exception points" on the waitlist:

- **Hepatocellular Carcinoma (HCC):** Patients with Stage T2 HCC automatically receive 22 disease-specific MELD points to prevent tumor growth beyond operable limits while waiting.
- **Other Exceptions:** Portopulmonary hypertension, hepatopulmonary syndrome, familial amyloid polyneuropathy, primary hyperoxaluria (which necessitates a combined liver-kidney transplant), and cystic fibrosis liver disease.

## Modifications to the MELD Score

### MELD-Na Score

In 2016, the MELD score was officially updated to incorporate the serum sodium concentration (**Na**) because hyponatremia is a powerful, independent predictor of waitlist survival in liver transplant candidates.

$$ \text{MELD-Na} = \text{MELD} + 1.32 \times (137 - \text{Na}) - [0.033 \times \text{MELD} \times (137 - \text{Na})] $$

### PELD Score (Pediatrics)

For pediatric patients under the age of 18 (with special weighting for those $< 12$ years or $< 1$ year of age), the **Pediatric End-Stage Liver Disease (PELD)** scale is used instead of MELD. The PELD score utilizes five variables:

1. Serum Albumin
2. Total Bilirubin
3. INR
4. Growth Failure
5. Age (< 1 year of age)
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
