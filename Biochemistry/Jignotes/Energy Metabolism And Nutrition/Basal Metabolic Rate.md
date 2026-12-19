---
status: pending
tags: []
subject: Biochemistry
topic: Energy Metabolism And Nutrition
up: 692
---

# Basal Metabolic Rate

### Definition of Basal Metabolic Rate (BMR)
Basal Metabolic Rate (BMR) is defined as the minimum amount of energy required by the body to maintain life at complete physical and mental rest in a post-absorptive state. It represents the energy expenditure necessary to sustain vital physiological functions such as the working of the [[heart]], respiration, brain function, and continuous cellular activities like ion transport (which heavily relies on the Na+-K+ ATPase pump).

*   **Resting Metabolic Rate (RMR):** A closely related term, RMR measures energy expenditure under less strictly controlled resting conditions (often non-fasting). RMR is typically 3% to 10% higher than BMR.

### Standard Conditions for BMR Measurement
To accurately measure true Basal Metabolic Rate, a subject must meet the following strict criteria:
1.  **Fasting State:** The subject must be in a post-absorptive state, meaning 12 to 18 hours after the last meal, to avoid the [[thermogenic effect of food]] (Specific Dynamic Action).
2.  **Physical and Mental Rest:** The individual must be awake but completely rested, usually lying in a recumbent position for at least 30 minutes prior to the test.
3.  **Thermoneutral Environment:** The surrounding temperature must be comfortable (around 25°C) to prevent energy expenditure for cooling or heating the body.
4.  **No Stimulants:** Avoidance of caffeine, [[nicotine]], and drugs that influence metabolism. 

### Measurement of BMR
BMR is measured by determining the heat produced by the body, utilizing either direct or indirect methods:
*   **Direct Calorimetry:** Measures the actual heat dissipated by the subject enclosed in a calorimeter.
*   **Indirect Calorimetry:** Measures the volume of oxygen consumed and carbon dioxide produced per unit of time. 
    *   **Closed-circuit method:** Commonly uses the Benedict-Roth apparatus. The subject breathes oxygen from a cylinder for a set time (e.g., 6 minutes). The consumed oxygen volume is measured, and the BMR is calculated based on the standard calorific value of oxygen (1 liter of $O_2$ consumed generates 4.825 kcal of heat).
    *   **Open-circuit method:** Uses devices like the Douglas bag to collect expired air for analysis.

> [!warning] Diagram Alert
> Line drawing showing the components of the Benedict-Roth apparatus including the spirometer, water jacket, soda lime container, and recording drum

#### Calculation and Expression of BMR
BMR is traditionally expressed as kilocalories per square meter of body surface area per hour (**kcal/sq.m/hour**). 
The [[Normal maintenance fluid and electrolyte requirements|body surface area]] can be calculated using the **DuBois formula**:
> **A = W^0.425 × H^0.725 × 71.84** 
> *(Where A = Area in cm², W = Weight in kg, H = Height in cm)*

### Normal Values of BMR

| Demographic / State | Normal BMR Value |
| :--- | :--- |
| **Adult Male** | 34–40 kcal/sq.m/hour (~1600 kcal/day) |
| **Adult Female** | 30–37 kcal/sq.m/hour (~1400 kcal/day) |
| **Quick Estimation Rule** | ~24 kcal/kg of body weight/day |

*Note: A BMR value falling between -15% and +20% of standard nomogram values is considered within the normal physiological range.*

### Factors Affecting BMR

BMR varies widely based on individual physiology, environment, and pathology. 

**Mnemonic to remember factors affecting BMR: "CHAMP TEDS"**
*   **C** - Climate
*   **H** - Hormones
*   **A** - Age
*   **M** - Muscle mass (Gender/Body composition)
*   **P** - Pregnancy
*   **T** - Temperature (Fever)
*   **E** - Exercise/Habits
*   **D** - Diet / Starvation
*   **S** - Sleep

| Factor | Effect on BMR | Biochemical / Physiological Rationale |
| :--- | :--- | :--- |
| **Age** | **Decreases** with age | Highest during infancy and childhood due to rapid growth and high lean body mass. Steadily declines in aging due to the replacement of muscle tissue with adipose tissue (which has a lower metabolic rate). |
| **Gender** | **Lower** in females | Females generally have a higher percentage of adipose tissue and lower lean body mass compared to males of the same weight. Female sex hormones also lower metabolic rate. |
| **Body Surface Area** | **Increases** directly | BMR is directly proportional to surface area. A taller, leaner person has a higher surface area and higher heat loss, requiring a higher BMR than a shorter, wider person of the same weight. |
| **Climate / Environment** | **Increases** in cold | Exposure to cold environments stimulates chemical thermogenesis to maintain body temperature. BMR is proportionally lower in tropical climates. |
| **[[Starvation]] / Undernutrition** | **Decreases** significantly | Prolonged fasting or severe diets lead to a profound adaptive drop in BMR (up to 50% decrease) to conserve energy and muscle protein. |
| **[[Fever]]** | **Increases** | BMR increases by approximately 10-12% for every 1°C (or ~7% for every 1°F) rise in body temperature due to the acceleration of cellular chemical processes. |
| **Hormones** | **Increases** or **Decreases** | **[[Thyroid hormones]]** ([[Thyroxine]]/[[Triiodothyronine]]) are the primary regulators of BMR. [[Epinephrine]], [[Cortisol]], and [[Growth hormone]] also elevate BMR. |
| **Pregnancy and Lactation** | **Increases** | Increased BMR in later stages of pregnancy represents the combined metabolism of the mother and the rapidly growing [[Human Chorionic Gonadotropin\|fetus]]. |
| **Sleep** | **Decreases** | BMR drops by about 10% during sleep due to complete muscular relaxation and decreased sympathetic tone. |
| **Drugs and Stimulants** | **Increases** or **Decreases** | Stimulants like caffeine, nicotine, and theophylline increase BMR. Drugs like beta-blockers and anesthetics decrease energy expenditure. |

### Clinical Significance of BMR

1.  **Diagnostic Aid in [[Thyroid Disorders in Pregnancy|Thyroid Disorders]]:**
    *   *[[Physiology/Jignotes/Thyroid Gland/Hyperthyroidism]]] ([[Thyrotoxicosis]] / [[Graves Disease|Graves' disease]]):** BMR is pathologically elevated (+50% to +100% above normal).
    *   *[[Physiology/Jignotes/Thyroid Gland/Hypothyroidism]]] ([[Myxedema]]):** BMR is significantly reduced (-30% to -40% below normal).
2.  **Evaluating Hypermetabolic states:** BMR is abnormally elevated in conditions involving increased cellular activity, such as [[leukemia]], [[polycythemia]], cardiac failure, and [[Systemic hypertension|hypertension]].
3.  **Assessing Endocrine Disorders:** BMR is elevated in [[Cushing Syndrome\|Cushing's syndrome]], [[Acromegaly]], and[[General Medicine/Jignotes/Endocrine/Pheochromocytoma]]]. It is decreased in [[adrenocortical hypofunction - Addison's disease|Addison's disease]] (adrenal insufficiency).
4.  **Dietary Planning:** Calculating an individual's BMR is the critical first step for dietitians and clinicians to establish baseline caloric requirements for weight management, treating obesity, or addressing protein-energy malnutrition.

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
---
