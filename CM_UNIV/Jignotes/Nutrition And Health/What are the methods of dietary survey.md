---
status: pending
tags: []
subject: Community medicine
topic: Nutrition And Health
up: 402
---

# What are the methods of dietary survey

# Methods of Dietary Survey

A dietary survey is a fundamental tool used to assess the nutritional status of individuals, families, and communities. By evaluating food consumption patterns, these surveys help estimate nutrient intakes and identify dietary inadequacies compared to standard requirements. 

The various methods employed for conducting a dietary survey include:

### 1. Weighment of Raw Foods
*   *Procedure*: The investigator visits the household and accurately weighs all raw food items just before they are cooked.
*   *Duration*: This method is typically conducted for 1 to 21 days, but **7 days** is the widely accepted standard, referred to as **_One Dietary Cycle_**.
*   *Advantages*: It provides direct, reliable, and highly accurate data regarding consumption.
*   *Disadvantages*: It is extremely time-consuming and tedious. Furthermore, housewives may alter their usual cooking proportions during the survey (Hawthorne effect).

### 2. Weighment of Cooked Foods (Recipe Method)
*   *Procedure*: The food is weighed after it has been cooked, and the unconsumed leftover food is weighed and deducted to find the exact consumption.
*   *Advantages*: Unconsumed cooked food is measured separately, yielding exact individual consumption.
*   *Disadvantages*: Families are often reluctant to cooperate with the weighing of prepared meals, making it difficult to implement.

### 3. Oral Questionnaire / 24-Hour Recall Method
*   *Procedure*: The subject is interviewed and asked to retrospectively recall everything they have eaten or drunk during the previous 24 hours (or sometimes 48 to 72 hours). 
*   *Advantages*: It is quick, easy to administer, and highly useful for surveying a large number of people in a short period of time.
*   *Disadvantages*: It is highly dependent on the subject's memory, making it prone to *recall bias* and inaccuracies.

### 4. Food Inventory / Log Book Method (Domestic Food Balance)
*   *Procedure*: An inventory of all the food stock present in the house is taken on the first day. Any food purchased during the week is added to the log, and the remaining stock at the end of the week is measured and subtracted.
*   *Advantages*: It is a relatively easy method that requires no direct, daily interference with the family's routine.
*   *Disadvantages*: It cannot be used if the head of the family is illiterate, and it fails to account for food eaten outside the home.

### 5. Diet Record / Questionnaire Method
*   *Procedure*: Literate subjects are provided with printed forms or plain paper and are asked to keep a meticulous record of their actual dietary intake for 1, 3, or 7 days.
*   *Advantages*: It successfully covers daily variations and offers a more accurate assessment than recall methods.
*   *Disadvantages*: It is a tedious procedure and is completely useless in illiterate populations.

### 6. Sample or Aliquot Method (Laboratory Analysis)
*   *Procedure*: A duplicate sample of every single food item consumed by the subject is collected in special bags, mixed, homogenized, and then sent for exact chemical analysis in a laboratory.
*   *Advantages*: It is the **most accurate** method for analyzing exact macro and micronutrient profiles.
*   *Disadvantages*: It is highly expensive and time-consuming, hence it is strictly reserved for clinical research.

### 7. Direct Measurement Method
*   *Procedure*: This is an experimental method strictly applicable to a metabolic or research ward setting. Every food item is accurately weighed to the nearest gram before serving, and the leftovers are deducted.

---

### 📊 Comparison of Key Dietary Survey Methods

| Method | Advantages | Disadvantages | Primary Suitability |
| :--- | :--- | :--- | :--- |
| **Weighment of Raw Foods** | Direct and highly reliable | Time-consuming | Standard community field surveys |
| **24-Hour Recall** | Quick and inexpensive | Memory-dependent (Recall bias) | Large-scale rapid assessments |
| **Food Inventory** | No daily household interference | Useless for illiterate families | Literate families/households |
| **Aliquot Method** | Most accurate nutrient breakdown | Expensive, requires a laboratory | Scientific clinical research |

---

### 🧠 Mnemonic to Remember Dietary Survey Methods

**"<u>W</u>e <u>W</u>ill <u>R</u>ecall <u>I</u>f <u>D</u>iet <u>A</u>llows"**
*   **<u>W</u>e**: **W**eighment of Raw Foods
*   **<u>W</u>ill**: **W**eighment of Cooked Foods
*   **<u>R</u>ecall**: 24-Hour **R**ecall Method
*   **<u>I</u>f**: **I**nventory (Log Book) Method
*   **<u>D</u>iet**: **D**iet Record Method
*   **<u>A</u>llows**: **A**liquot (Sample) Method

---

### 🩺 Clinical Relevance
*   **Nutritional Deficiencies & Endemic Diseases**: Dietary surveys help establish the link between local food habits and specific diseases. For instance, discovering high *Khesari dal* (Lathyrus sativus) consumption via diet surveys helps pinpoint the etiology of endemic **Neurolathyrism**.
*   **Non-Communicable Diseases (NCDs)**: In clinics managing diabetes, hypertension, or coronary heart disease (CHD), diet surveys (specifically 24-hour recalls or diet records) are critical for evaluating the daily intake of saturated fats, total calories, and salt. This data is used to recommend a *Prudent Diet* or *DASH Diet*.
*   **Maternal & Child Health**: Surveying pregnant and lactating mothers helps identify deficits in protein-energy ratios and critical micronutrients (like iron and folic acid), allowing community physicians to correct negative nitrogen balances and prevent low birth weight (LBW). 

> [!warning] Diagram Alert
> A flowchart demonstrating the stepwise execution of the 24-Hour Dietary Recall Method—starting from taking the history of the last meal, estimating portion sizes using standard cups/spoons, and calculating the final caloric deficit against the RDA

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
