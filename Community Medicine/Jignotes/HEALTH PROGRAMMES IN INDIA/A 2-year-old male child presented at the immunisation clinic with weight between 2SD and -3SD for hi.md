---
status: pending
tags: []
subject: Community Medicine
topic: HEALTH PROGRAMMES IN INDIA
up: 212
---

# A 2-year-old male child presented at the immunisation clinic with weight between 2SD and -3SD for his age. What measures will you take for his management under the ICDS scheme? Enumerate the beneficiaries under the scheme. Discuss the services provided under this scheme.

### Management of the Child Under ICDS Scheme

**Case Assessment:**
A 2-year-old male child with weight between **-2SD and -3SD** falls into the **Yellow Zone** on the WHO Growth Chart.
*   **Diagnosis:** **Moderately Underweight** (Mild to Moderate Malnutrition).
*   **Target:** Prevent progression to Severe Acute Malnutrition (Red Zone/ < -3SD) and promote catch-up growth.

**Management Measures:**

1.  **Nutritional Support (Supplementary Nutrition):**
    *   Since the child is < 3 years old, he should be provided with **Take Home Ration (THR)**.
    *   **Nutritional Norms:** He must receive **500 Calories** and **12-15 grams of Protein** per day for 300 days in a year.
2.  **Growth Monitoring:**
    *   The Anganwadi Worker (AWW) must weigh the child **monthly** and plot the weight on the growth chart to monitor the trajectory.
    *   **Goal:** Upward trend of the growth curve.
3.  **Health Interventions:**
    *   **Deworming:** Administer **Albendazole** (400 mg or age-appropriate dose) if not given recently (biannual).
    *   **Vitamin A Prophylaxis:** Check immunization card; ensure age-appropriate [[Vitamin A]] dosing.
    *   **Treat Infections:** Assess for diarrhea or ARI. If diarrhea is present, provide **ORS and Zinc**.
4.  **Nutrition and Health Education (Counseling):**
    *   Educate the mother on **Home Based Nutritional Care**.
    *   Focus on energy-dense complementary feeding using locally available foods.
    *   Counsel on hygiene and sanitation to prevent recurrent infections.

---

### Beneficiaries of the ICDS Scheme

The **[[ICDS Scheme|Integrated Child Development Services (ICDS)]]** scheme covers the following vulnerable groups:

1.  **Children:** Age 0 to 6 years.
2.  **Pregnant Women.**
3.  **Lactating Mothers.**
4.  **Women:** Age 15–45 years (specifically for Nutrition and Health Education).
5.  **Adolescent Girls:** Age 11–18 years (Under specific schemes like [[ICDS Scheme\|Kishori Shakti Yojana]] or SABLA linked with ICDS).

---

### Services Provided Under ICDS Scheme

The ICDS delivers a **Package of Six Services** in an integrated manner to maximize impact.

**Mnemonic:** **S-I-H-R-N-N** (Think: **SIHR**-**N**utrition **N**etwork)

1.  **S**upplementary Nutrition
2.  **I**mmunization
3.  **H**ealth Check-up
4.  **R**eferral Services
5.  **N**utrition and Health Education
6.  **N**on-formal Pre-school Education

#### Details of Services

| **Service** | **Target Group (Beneficiaries)** | **Service Provider** |
| :--- | :--- | :--- |
| **1. Supplementary Nutrition** | Children < 6 years, Pregnant & Lactating Mothers, Adolescent Girls | **Anganwadi Worker (AWW)** & Helper |
| **2. Immunization** | Children < 6 years, Pregnant Women | **ANM** / MO (AWW assists) |
| **3. Health Check-up** | Children < 6 years, Pregnant & Lactating Mothers | **ANM** / MO / AWW |
| **4. Referral Services** | Children < 6 years, Pregnant & Lactating Mothers | AWW / ANM / MO |
| **5. Nutrition & Health Education** | Women (15–45 years) | AWW / ANM / MO |
| **6. Non-formal Pre-school Education** | Children 3–6 years | **AWW** |

**Revised Nutritional Norms (Calories & Protein):**

| **Category** | **Calories (Kcal/day)** | **Protein (g/day)** | **Form of Feed** |
| :--- | :--- | :--- | :--- |
| **Children (6 months – 3 years)** | 500 | 12 – 15 | Take Home Ration (THR) |
| **Children (3 – 6 years)** | 500 | 12 – 15 | Hot Cooked Meal + Morning Snack |
| **Severely Malnourished Children** (6m – 6yrs) | 800 | 20 – 25 | THR / Hot Cooked Meal |
| **Pregnant & Lactating Mothers** | 600 | 18 – 20 | Take Home Ration (THR) |

> [!warning] Diagram Alert
> Flowchart showing the delivery of ICDS services centering around the Anganwadi Centre

---
### Clinical Relevance
**Growth Chart Interpretation:**
*   **Green Zone:** Normal weight.
*   **Yellow Zone:** Moderately Underweight (-2SD to -3SD). Needs home care and supplementation.
*   **Red Zone:** Severely Underweight (< -3SD). Needs priority supplementation and medical referral if complications exist.

**Note:** The Anganwadi Worker is the focal point for delivery, but services like Immunization and Health Check-ups are delivered by the Health System (ANM/MO) with support from the AWW.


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
