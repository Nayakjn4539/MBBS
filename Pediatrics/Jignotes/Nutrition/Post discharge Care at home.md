---
status: pending
tags: []
subject: Pediatrics
topic: Nutrition
up: 78
---

# Post discharge Care at home

### Post-Discharge Care at Home for [[Severe Acute Malnutrition]] (SAM)

The management of Severe Acute Malnutrition (SAM) does not end with hospital discharge; the home-based rehabilitation phase is critical to ensure continued catch-up growth, prevent relapse, and support cognitive development. The principles of post-discharge care mirror the supervised home management of uncomplicated SAM. 

> [!warning] Diagram Alert
> Flowchart illustrating the transition from inpatient SAM management to outpatient community-based care, detailing the criteria for discharge and the components of home care

#### Criteria for Discharge from Hospital
A child is deemed ready to transition from inpatient hospital care to post-discharge home care when specific clinical and social parameters are met.

**Clinical Criteria for the Child:**
*   **Standard Discharge:** The child has no [[edema]] for at least 2 weeks. 
*   **Anthropometry:** Weight-for-height Z-score (WHZ) reaches –2 SD or higher, OR Mid-upper arm circumference (MUAC) is greater than 12.5 cm.
*   **Appetite and Health:** The child is eating adequate and nutritious home food and all acute infections or medical complications have been treated.
*   **Weight Gain:** The child demonstrates consistent weight gain for at least 3 consecutive days.
*   **Infants < 6 months:** Medical complications are resolved, the infant has a good appetite, and shows satisfactory weight gain (above the median of the WHO growth velocity standards or > 5 g/kg/day for 3 successive days) on either exclusive breastfeeding or replacement feeding.

**Early Discharge Criteria (If strong community-based care is available):**
*   WHZ is at least $\le$ –2 SD with no edema for 2 weeks.
*   MUAC $\le$ 12.5 cm with no edema for 2 weeks.
*   Good appetite with completed antibiotic treatment.
*   Weight gain of at least 5 g/kg/day for 3 consecutive days.
*   The caretaker is sensitized and ASHA workers can ensure regular follow-up.

**Caregiver/Maternal Criteria:**
*   Able to take care of the child and prepare appropriate energy-dense foods.
*   Trained in providing sensory stimulation and play therapy.
*   Educated on recognizing common health problems and danger signs.

---

#### Components of Post-Discharge Home Care

Successful home management relies on a multi-pronged approach encompassing nutrition, medical prophylaxis, psychosocial stimulation, and community monitoring. 

**1. Nutritional Rehabilitation**
*   **Breastfeeding:** Continue exclusive or complementary breastfeeding on demand.
*   **Energy-Dense Diet:** Feed the child frequently with energy and nutrient-dense home foods. The diet should provide adequate calories (150–220 kcal/kg/day) and proteins (4–6 g/kg/day). 
*   **Feeding Frequency:** Provide meals 6 to 7 times per day.
*   **Locally Available Foods:** Utilize locally sourced, culturally acceptable items such as Khichdi, Dalia, banana, curd-rice, and amylase-rich foods (ARF). Addition of oil/ghee and sprouting/malting enhances the caloric and nutrient value of the food.

**2. Medical and Preventive Care**
*   **Immunization:** Ensure the child's [[immunization schedule]] is complete, and administer all due booster vaccines.
*   **Micronutrient Supplementation:** 
    *   Continue daily multivitamin supplements and minerals.
    *   Continue iron supplementation (3 mg/kg/day) for 2 months to replenish iron stores, ensuring this is only given *after* the child has started gaining weight.
*   **Biannual Prophylaxis:** Ensure that Vitamin A supplementation and [[antihelminthic drugs]] (such as a single dose of [[albendazole]]) are administered every 6 months.

**3. Sensory Stimulation and Emotional Support**
Severe malnutrition severely impairs mental and behavioral development. Physical recovery must be paired with cognitive rehabilitation.
*   Provide a cheerful, stimulating home environment with tender loving care (TLC).
*   Engage the child in structured play therapy using simple, safe household objects or homemade toys for 15–30 minutes daily.
*   Encourage age-appropriate physical activities (e.g., walking, running, tumbling) as soon as the child's physical health permits.

---

#### Follow-up and Monitoring

Continuous monitoring by the healthcare system is essential until the child fully recovers.

| Follow-up Phase | Frequency | Key Actions Performed by Healthcare Workers |
| :--- | :--- | :--- |
| **Initial Phase** | Weekly | Monitor weight, height, MUAC, and check for edema. |
| **Post-Discharge (Early)** | At 1, 2, and 4 weeks | Assess eating habits, ensure vitamins are given, check for infections. |
| **Post-Discharge (Late)** | Monthly for 6 months | Monitor anthropometry until weight reaches -1 SD; reinforce caregiver education. |
| **Long-Term** | 6-monthly for 2 years | Growth monitoring, biannual [[Vitamin A]] and deworming. |

**Role of Community Health Workers:**
ASHA workers and ANM workers must be informed about the discharged patient. They are responsible for conducting home visits—initially daily, and later twice a week—to supervise feeding, hygiene, and developmental progress. 

---

#### Caregiver Education and Counseling

Empowering the mother or caregiver is the most sustainable way to prevent relapse.
*   **Feeding Practices:** Counsel on the preparation of hygienic, appropriate complementary foods.
*   **Hygiene:** Emphasize the importance of strict hand hygiene to prevent recurrent gastrointestinal and respiratory infections.
*   **Danger Signs:** Teach caregivers to identify signs of deterioration that require immediate return to the health facility (e.g., refusal to feed, lethargy, hypothermia, severe diarrhea, or fast breathing).

> **Mnemonic for Post-Discharge SAM Care: C-A-R-E-S**
> **C** - **C**alories (Energy-dense, frequent home foods)
> **A** - **A**ffection & stimulation (Play therapy and TLC)
> **R** - **R**outine follow-up (Weekly/monthly tracking by ASHA/ANM)
> **E** - **E**ssential supplements (Iron, Vit A, Albendazole)
> **S** - **S**hots (Ensure booster immunizations are up to date)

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
