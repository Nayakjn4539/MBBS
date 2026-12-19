---
status: pending
tags: []
subject: Pediatrics
topic: Growth
up: 9
---

# Growth Charts and growth criterias used

### Growth Charts and Growth Criteria

Growth charts are fundamental tools used in pediatrics to perform an objective assessment of [[Assesment of Physical Growth#Anthropometric Parameters|anthropometric parameters]] and monitor the continuous growth of a child. They consist of a series of percentile curves or Z-score lines that illustrate the distribution of specific body measurements across different ages in a healthy reference population.

#### Basics of Growth Charts
*   **Structure**: 
    *   **X-axis**: Represents the age of the child (in months or years).
    *   **Y-axis**: Represents the growth parameter being measured (e.g., Weight, Height, Head circumference, or Body mass index).
*   **Percentile**: Represents the rank of an individual's measurement in a theoretical group of 100 peers. For example, a child on the 25th percentile for height is taller than 24 children and shorter than 75 children of the same age and sex.
*   **Standard deviation score (SDS) / [[Assesment of Physical Growth|Z-score]]**: Expresses how many standard deviations an observation lies above or below the population mean. It allows the comparison of different observations between individuals.
    *   **Formula**: `Z-score = (Observed value - mean value) / Standard deviation`
    *   *Note*: The 3rd and 97th percentiles roughly correspond to -2 SD and +2 SD, respectively. Values between these lines are generally considered normal.

> [!warning] Diagram Alert
> normal growth curve tracking along a percentile line versus a curve crossing two major percentile lines indicating growth faltering

#### Commonly Used Growth Charts
*   **WHO Child Growth Standards (2006)**: Used globally for children from birth to 5 years. Based on the Multicentre Growth Reference Study (MGRS). These charts establish the exclusively breastfed infant as the normative growth model and provide data on how children *should* grow.
*   **IAP Growth Charts (2015)**: Formulated by the Indian Academy of Pediatrics. Provides updated growth reference charts for Indian children aged 5 to 18 years.
*   **CDC Growth Charts**: Based on US children (mostly formula-fed) from 1977. 
*   **Mamta card / Anganwadi charts**: Uses the WHO weight-for-age standard for children up to 5 years. It is color-coded with three tracks: Green (normal), Yellow (moderately underweight), and Orange (severely underweight).
*   **Specialized Charts**: 
    *   **Fenton growth chart**: Used for preterm and low birth weight babies (up to 50 weeks postmenstrual age).
    *   **Intergrowth 21 charts**: For weight, height, and head circumference of neonates with respect to gestational age.
    *   Condition-specific charts are available for [[Down syndrome]], [[Achondroplasia]], and [[Cerebral palsy]].

#### Frequency of Growth Monitoring
Routine monitoring helps in calculating the Growth velocity (rate of growth over time), which is a better indicator of health than a single static measurement.

| Age Group | Frequency of Monitoring | Parameters to Measure |
| :--- | :--- | :--- |
| **Birth to 15 months** | During vaccination visits (Birth, 6-10-14 weeks, 6, 9, 15 months) | Length, weight, and head circumference |
| **18 months to 3 years** | 6-monthly | Length/height, weight, and head circumference |
| **3 to 5 years** | 6-monthly | Height and weight |
| **6 to 8 years** | 6-monthly | Height, weight, and yearly BMI |
| **9 to 18 years** | Yearly | Height, weight, BMI, and Sexual Maturity Rating (SMR) |

#### Growth Criteria and Interpretation
Classification of nutritional and growth status depends on the age of the child and the standard used.

**1. Criteria for Children $\le$ 5 Years (Based on WHO MGRS Standards)**
| Nutritional Status | Anthropometric Index | Cut-off Criteria |
| :--- | :--- | :--- |
| **[[Growth Charts and growth criterias used\|Stunting]] (Chronic Malnutrition)** | Length/Height-for-age | < -2 SD |
| **Severe Stunting** | Length/Height-for-age | < -3 SD |
| **Wasting (Acute Malnutrition)** | Weight-for-length/height | < -2 SD |
| **Severe Wasting** | Weight-for-length/height | < -3 SD |
| **[[Assesment of Physical Growth\|Underweight]]** | Weight-for-age | < -2 SD |
| **Severe Underweight** | Weight-for-age | < -3 SD |
| **Overweight** | Weight-for-length/height OR BMI | > +2 SD |
| **[[Obesity]]** | Weight-for-length/height OR BMI | > +3 SD |

**2. Criteria for Children > 5 Years (Based on IAP 2015 Charts)**
In older children, Body mass index (BMI) and Height are the primary tools for assessment. BMI cut-offs are extrapolated from adult equivalents of 23 kg/m² (overweight) and 27 kg/m² (obesity) for the Indian population.

| Nutritional Status | Parameter | Cut-off Criteria |
| :--- | :--- | :--- |
| **[[Short stature]]** | Height-for-age | < 3rd centile (or < -2 SD) |
| **Thinness** | BMI-for-age | < 3rd centile (or < -1.88 SDS) |
| **Overweight** | BMI-for-age | > 23rd adult equivalent centile (approx. 71st-75th centile / +0.55 to +0.67 SDS) |
| **Obesity** | BMI-for-age | > 27th adult equivalent centile (approx. 90th-95th centile / +1.33 to +1.63 SDS) |

#### Red Flags: Criteria for Referral
A child's growth trajectory must be monitored for sudden deviations. The following scenarios warrant immediate detailed medical evaluation:

*   **0–3 years**: 
    *   Parameters (Length/height, weight, or head circumference) falling below the 3rd percentile or rising above the 97th percentile.
    *   Crossing of two major percentile lines (upward or downward).
    *   Weight loss or no weight gain for a month during the first 6 months of life.
    *   No weight gain for 2–3 consecutive months between 6–12 months of age.
*   **3–9 years**: 
    *   Height or weight lying beyond the 3rd to 97th percentile range.
    *   Rate of growth (height velocity) < 5 cm/year.
    *   Crossing of two major percentile lines.
    *   BMI > 85th percentile.
    *   Signs of [[precocious puberty]] (e.g., girls with breast buds before 8 years; boys with testicular enlargement before 9 years).
*   **9–18 years**: 
    *   Height beyond the 3rd to 97th percentile.
    *   BMI > 85th percentile.
    *   Arrest of puberty for more than 2 years.
    *   No signs of puberty by 14 years in girls (no breast bud) or by 16 years in boys.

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
