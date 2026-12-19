---
status: Exam2
tags: []
subject: Community medicine
topic: Nutrition And Health
up: 388
---

# Evaluate Mid day meal programme

### **Evaluation of Mid-Day Meal Programme (MDMP)**

The Mid-Day Meal Programme (MDMP), universally known as the School Lunch Programme, was launched in 1961 by the Ministry of Education (first initiated in Tamil Nadu). It has been recently revamped and renamed as the **PM POSHAN Shakti Nirman Scheme** to cover children from pre-primary (Balavatikas) up to class VIII.

#### **Core Objectives**
*   To attract children to schools to increase enrollment and regular attendance.
*   To reduce the school drop-out rate, particularly among lower socio-economic groups.
*   To improve the nutritional and overall health status of primary school children.

#### **Guiding Principles of MDMP**
To remember the core principles of formulating a mid-day meal, use the funny and easy mnemonic: **"S O U P S"**

*   **<u>S</u>upplement, not a substitute:** The meal must act as a nutritional addition to the child's home diet, not a replacement.
*   **<u>O</u>ne-third energy, One-half protein:** It must supply at least 1/3rd of the daily calorie (energy) requirement and 1/2 of the daily protein requirement.
*   **<u>U</u>se local foods:** Locally available and culturally acceptable food items should be prioritized to keep costs low.
*   **<u>P</u>rice must be low:** The overall cost of the meal should be reasonably low and affordable for the state.
*   **<u>S</u>imple cooking & changing menu:** Complicated cooking procedures must be avoided, and the menu must be changed frequently to prevent monotony.

#### **Nutritional Norms (As per Revised Guidelines)**
| **Food Item / Nutrient** | **Primary Classes (I - V)** | **Upper Primary Classes (VI - VIII)** |
| :--- | :--- | :--- |
| **Food grains** | 100 grams | 150 grams |
| **Pulses** | 20 grams | 30 grams |
| **Vegetables (including leafy)** | 50 grams | 75 grams |
| **Oils & Fats** | 5 grams | 7.5 grams |
| **Salt & Condiments** | As per need (Iodized salt) | As per need (Iodized salt) |
| **Total Calories** | **450 Kcal** | **700 Kcal** |
| **Total Proteins** | **12 grams** | **20 grams** |
*Data derived from recent MDMS nutritional guidelines*.

#### **Evaluation and Bottlenecks**
While the MDMP is the largest school feeding program globally, independent evaluations have highlighted several critical shortfalls and bottlenecks that hamper its effectiveness:

1.  **Substitute vs. Supplement:** The most significant failure is that parents often view the school meal as a replacement for a home meal. Children who eat at school are frequently fed less at home, defeating the "supplementary" purpose.
2.  **Enrollment Discrepancy:** Evaluation studies have failed to reveal a significant or proportionate increase in school enrollment commensurate with the massive financial investment made into the scheme.
3.  **Logistical Failures:** There is a frequent lack of continuity in the supply of food materials to the feeding centers, compounded by pilferage and corruption in the distribution channels.
4.  **Inadequate Infrastructure:** Many schools suffer from an absolute lack of proper cooking areas, clean utensils, and safe storage facilities, which raises concerns about food hygiene and contamination.
5.  **Inadequate Feeding Days:** The National Institute of Nutrition (NIN) recommends a minimum of **250 feeding days** per year to have a measurable impact on a child's nutritional status. Many schools fail to adhere to this minimum requirement.
6.  **Lack of Health Integration:** The program often operates in isolation, lacking complementary health-related activities such as routine deworming, vitamin A supplementation, or health education. 
7.  **Poor Community Involvement:** Local community and parental participation, which is vital for monitoring the quality and hygiene of the food served, is conspicuously absent in many regions.

> [!warning] Diagram Alert
> A flowchart depicting the implementation structure of the PM POSHAN Scheme from the Ministry of Education down to the Gram Panchayat and local school level, highlighting areas prone to "bottlenecks" such as supply chain logistics and school-level infrastructure.

#### **Clinical Relevance**
Undernutrition severely impairs a child's cognitive development, motor skills, and scholastic achievement. By ensuring that the midday meal provides exact, targeted nutritional values (like 450-700 Kcal and 12-20g of high-quality protein), we can directly prevent chronic **Protein-Energy Malnutrition (PEM)**, stunting, and wasting. Furthermore, the mandatory use of *iodized salt* and integration of the meal with *Weekly Iron and Folic Acid Supplementation (WIFS)* tackles the invisible epidemic of "hidden hunger" (micronutrient deficiencies) in school-going children.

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
