---
status: pending
tags: []
subject: Community medicine
topic: Nutrition And Health
up: 392
---

# Iodine deficiency disorder and its control

# Iodine Deficiency Disorders (IDD) and Its Control

## 1. Agent Factors & Nutritional Basics
Iodine is an essential micronutrient required for the synthesis of the thyroid hormones, **_thyroxine (T4)_** and **_triiodothyronine (T3)_**. These hormones are crucial for normal physical growth and mental development from the fetal stage through adulthood. 

*   **Total Body Content:** The adult human body contains about 50 mg of iodine.
*   **Normal Blood Level:** 8–12 micrograms/dl.
*   **Daily Requirements:** 
    *   **Adults:** 150 mcg/day.
    *   **Pregnancy & Lactation:** 250 mcg/day.
    *   **School Children (6-12 years):** 120 mcg/day.
    *   **Pre-school Children & Infants:** 90 mcg/day.

## 2. Dietary Sources & Goitrogens
About 90% of our daily iodine comes from food, and the remaining 10% comes from drinking water. 
*   **Rich Sources:** Seafoods (sea fish, sea salt) and cod liver oil. 
*   **Poor Sources:** Freshwater fish and foods grown in iodine-depleted soil (common in mountainous, flood-prone regions like the sub-Himalayan belt).

### Goitrogens
Goitrogens are chemical substances that interfere with iodine utilization by the thyroid gland, leading to the development of goitre.
*   **Key Chemical Agents:** _Cyanoglycosides_ and _Thiocyanates_.
*   **Dietary Sources:** Cabbage, cauliflower, maize, bamboo shoots, and sweet potatoes.

> **Mnemonic for Goitrogens:** **C**razy **C**ats **M**ake **S**weet **B**iscuits
> *   **C**abbage
> *   **C**auliflower
> *   **M**aize
> *   **S**weet Potatoes
> *   **B**amboo Shoots

## 3. The Spectrum of Iodine Deficiency Disorders (IDD)
Iodine deficiency is no longer equated merely with goitre; it encompasses a wide spectrum of physical and mental abnormalities affecting individuals from the intrauterine period to adulthood. It is the world’s single most significant cause of preventable brain damage and mental retardation.

> [!warning] Diagram Alert
> Flowchart demonstrating the progression of Iodine Deficiency from soil depletion to maternal hypothyroidism, leading to the varied clinical spectrum of IDD across different age groups

| Life Stage | Clinical Manifestations / Disorders |
| :--- | :--- |
| **Fetus** | Abortions, Stillbirths, Congenital anomalies, Increased perinatal mortality, Neurological cretinism (deaf-mutism, squint, spastic diplegia), Myxedematous cretinism (dwarfism, severe mental deficiency). |
| **Neonate** | Neonatal goitre, Neonatal hypothyroidism. |
| **Child & Adolescent** | Goitre, Juvenile hypothyroidism, Retarded physical development, Delayed motor milestones, Subnormal intelligence (loss of 10-15 IQ points), Hearing and speech defects. |
| **Adult** | Goitre with its complications, Hypothyroidism, Impaired mental function, Iodine-induced hyperthyroidism. |

**Clinical Relevance:** 
Pregnant mothers transfer very minimal thyroid hormones to the fetus. The fetus depends on inorganic iodine from the mother's food to synthesize its own thyroid hormones after the first trimester. Severe deficiency during this critical window leads to irreversible brain damage and endemic cretinism.

## 4. Epidemiological Assessment & Diagnosis
To evaluate the burden of IDD in a community, several epidemiological indicators are used:
1.  **Prevalence of Goitre:** Assessed by palpation or ultrasound. 
    *   *Grade 0:* No palpable or visible goitre.
    *   *Grade 1:* Palpable but not visible (moves up on swallowing).
    *   *Grade 2:* Visible and palpable.
2.  **Urinary Iodine Excretion (UIE):** The _principal impact indicator_ to monitor current iodine intake levels. 
3.  **Neonatal Hypothyroidism:** A highly sensitive pointer to environmental iodine deficiency, monitored via neonatal TSH or T4 levels.
4.  **Prevalence of Cretinism**.

## 5. Prevention and Control Strategies 
The Government of India runs the **National Iodine Deficiency Disorders Control Programme (NIDDCP)**, originally launched in 1962 as the National Goitre Control Programme.

### A. Iodized Salt (Universal Salt Iodization)
Fortification of common salt with iodine is the most economical, convenient, and effective public health measure for mass prophylaxis. 
*   **Chemical used:** Potassium iodate (preferred as it ensures better retention of iodine).
*   **Standards for Iodization (PFA Act):**
    *   At the production level: **<u>Not less than 30 ppm</u>**.
    *   At the consumer level: **<u>Not less than 15 ppm</u>**.

### B. Double Fortified Salt (DFS)
Developed by the National Institute of Nutrition (Hyderabad), DFS contains both Iron and Iodine (potassium iodate and ferrous sulphate) to combat IDA and IDD simultaneously. It provides 40 mcg of Iodine and 1 mg of Iron per gram of salt.

### C. Iodized Oil
Used in hyper-endemic regions where salt iodization is not immediately feasible. 
*   **Intramuscular Injection:** 1 ml of poppy-seed oil provides protection for about 4 years.
*   **Oral Administration:** 2 ml dose is effective for 2 years.

### D. Monitoring & Surveillance
*   Establishing IDD Control Cells and monitoring laboratories in all states to test salt and urinary iodine.
*   **Target Indicators for Elimination:**
    *   Median Urinary Iodine Excretion: > 100 mcg/L.
    *   Total Goitre Rate (TGR) in children aged 6-12 years: < 5%.
    *   Proportion of households consuming adequately iodized salt: > 90%.
    *   Urinary iodine below 50 mcg/L in < 20% of the population.

### E. Mass Communication and Training
*   Health education regarding the importance of daily consumption of iodized salt.
*   The **"Smiling Sun"** logo is imprinted on salt packets to help illiterate populations identify adequately iodized salt. 
*   Global Iodine Deficiency Disorders Prevention Day is observed on **October 21st** every year.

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
