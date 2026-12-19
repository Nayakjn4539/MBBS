---
status: pending
tags: []
subject: Community medicine
topic: Demography And Family Planning
up: 247
---

# During family survey in a rural area of

### a) Calculation of Dependency Ratios

Given a total population of 100,000:
*   **Population (0-14 years):** 25% of 100,000 = 25,000
*   **Population (15-64 years):** 60% of 100,000 = 60,000 (Economically productive age group)
*   **Population (> 65 years):** 15% of 100,000 = 15,000

The **Dependency Ratio** is the proportion of persons above 65 years and children below 15 years considered dependent on the economically productive age group (15-64 years). 

| **Type of Dependency Ratio** | **Formula** | **Calculation** | **Result** |
| :--- | :--- | :--- | :--- |
| **Total Dependency Ratio** | $\frac{\text{Pop. (0-14 years)} + \text{Pop. (> 65 years)}}{\text{Pop. (15-64 years)}} \times 100$ | $\frac{25,000 + 15,000}{60,000} \times 100$ | **66.67%** (or 66.67 per 100) |
| **Young Age Dependency Ratio** | $\frac{\text{Pop. (0-14 years)}}{\text{Pop. (15-64 years)}} \times 100$ | $\frac{25,000}{60,000} \times 100$ | **41.67%** (or 41.67 per 100) |
| **Old Age Dependency Ratio** | $\frac{\text{Pop. (> 65 years)}}{\text{Pop. (15-64 years)}} \times 100$ | $\frac{15,000}{60,000} \times 100$ | **25.00%** (or 25 per 100) |

*Clinical/Public Health Relevance:* A high dependency ratio indicates increased strain on the productive part of the population to support the upbringing of the youth and the pensions/healthcare of the elderly.

> [!warning] Diagram Alert
> age-sex population pyramid showing the demographic structure with 25% youth, 60% adults, and 15% elderly to illustrate the dependency burden

---

### b) Health Problems of the Elderly

Health problems of the aged can be broadly classified into three major categories based on their origin and chronicity.

**Mnemonic to remember geriatric problems:** **OLD AGE**
*   **O**steoarthritis & Osteoporosis 
*   **L**ong-term chronic illnesses (Cancer, COPD)
*   **D**iabetes & Degenerative vascular diseases (CHD, HTN)
*   **A**ccidents (Falls)
*   **G**enitourinary issues (Prostate, Incontinence)
*   **E**motional & Eye problems (Cataract, Glaucoma, Depression)

#### 1. Problems Due to the Ageing Process (Senescence)
These are physiological deteriorations resulting in a lowering of biological efficiency.
*   **Special Senses:** Senile cataract, glaucoma, and nerve deafness.
*   **Respiratory:** Senile emphysema.
*   **Musculoskeletal:** Osteoporosis affecting mobility, brittleness of bones, and weakness of muscles.
*   **Others:** Loss of skin elasticity, thinning of hair, unsteadiness of gait, and sluggish reflexes.

#### 2. Problems Associated with Long-Term Illness
Certain chronic diseases are significantly more frequent among the elderly.
*   **Cardiovascular System:** Degenerative diseases of the heart and blood vessels (atherosclerosis, hypertension, and coronary heart disease) are the major causes of death.
*   **Metabolic:** Diabetes mellitus is a leading cause of death as the population grows older, with ~75% of diabetics being over 50 years of age.
*   **Locomotor System:** Disorders like osteoarthritis, rheumatoid arthritis, gout, fibrositis, myositis, and spondylitis cause massive discomfort and disability.
*   **Malignancies:** The incidence of cancer rises rapidly after the age of 40 (e.g., prostate cancer is very common after 65).
*   **Genitourinary System:** Enlarged prostate, frequency and urgency of micturition, nocturia, and dysuria.
*   **Accidents:** Due to osteoporosis and decalcification, minor falls frequently result in fractures (e.g., fracture neck of femur). *Accidents are more common in the home than outside*.

#### 3. Psychological Problems
*   **Mental Changes:** Characterized by impaired memory, rigidity of outlook, and a profound dislike of change. Senile dementia and Alzheimer's are prominent issues.
*   **Emotional Disorders:** Failure to adapt to the realities of ageing can result in bitterness, inner withdrawal, severe depression, weariness of life, and even suicide.
*   **Sexual Adjustment:** Cessation of reproduction (menopause) and diminution of sexual activity may lead to emotional disturbances, irritability, and jealousy.

> [!warning] Diagram Alert
> flowchart showing the classification of health problems of the elderly into physiological ageing, long-term pathological conditions, and psychological problems

---

### c) Lifestyle Modifications for Healthy Ageing

Careful attention to lifestyle factors can significantly postpone or prevent many diseases of later life.

**Mnemonic for Healthy Ageing:** **S.W.E.D.E.S.**
*   **S**top Smoking
*   **W**eight Management
*   **E**xercise Regularly
*   **D**iet & Nutrition
*   **E**liminate/Moderate Alcohol
*   **S**ocial Activities

*   <u>**Diet and Nutrition:**</u> Overnutrition and excessive saturated fat intake should be avoided. The diet must be balanced, low in saturated fats/oils, low in salt and sugar, and rich in fruits, vegetables, and high dietary fibre. Adequate calcium and vitamin D supplementation is vital to prevent osteoporotic fractures.
*   <u>**Regular Physical Exercise:**</u> Moderate exercise helps control weight, relieves stress, improves blood circulation, and lowers blood pressure/blood sugar. Crucially, it improves balance and flexibility, thereby heavily reducing the dangers of falls and fractures.
*   <u>**Weight Control:**</u> Maintaining an optimum Body Mass Index (BMI) prevents the exacerbation of osteoarthritis (especially of weight-bearing joints like knees), diabetes, hypertension, and coronary heart disease.
*   <u>**Cessation of Smoking:**</u> Former smokers live significantly longer. Smoking cessation at the age of 50 years reduces the risk of dying within the next 15 years by an impressive 50%. 
*   <u>**Moderation of Alcohol:**</u> Older people achieve higher blood alcohol concentrations due to an age-related decrease in body water. Alcohol must be strictly limited to prevent liver diseases, hypertension, depression, and gout.
*   <u>**Social Activities and Engagement:**</u> Social isolation negatively impacts health. The elderly should be encouraged to mix with peers, join community activities, and cultivate hobbies. The psychological support gained from socializing creates a sense of belonging and aids significantly in recovering from illnesses.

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
