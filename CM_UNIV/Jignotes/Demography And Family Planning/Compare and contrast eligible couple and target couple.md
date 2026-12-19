---
status: pending
tags: []
subject: Community medicine
topic: Demography And Family Planning
up: 274
---

# Compare and contrast eligible couple and target couple

### **Eligible Couple vs. Target Couple: A Comparative Overview**

#### **1. Eligible Couple**
An **eligible couple** is defined as a currently married couple wherein the wife is in the reproductive age group (generally 15 to 45 years) and the partners have *not* adopted terminal methods of family planning (i.e., neither partner is sterilized). 

*   **Prevalence:** In India, there are approximately **150 to 180 eligible couples per 1,000 population**.
*   **Vulnerability:** About 20% of these couples fall in the younger age group of 15–24 years. 
*   **Service Delivery:** All eligible couples require Family Planning (FP) services. Health workers maintain an **Eligible Couple Register** at the sub-center level to organize and track FP services.

#### **2. Target Couple**
The term **target couple** was coined to pinpoint a high-priority group *within* the broader category of eligible couples. 
*   **Original Definition:** It historically referred to couples who have completed their family and have had **2 to 3 living children**. 
*   **Focus:** Family planning initiatives—especially permanent sterilization methods like vasectomy or tubectomy—were largely directed at this specific cohort.
*   **Evolution:** Over time, the definition was gradually broadened to include couples with one child or even newly married couples in order to promote early acceptance of birth spacing methods. Because of this gradual widening of its scope, the term "target couple" has lost its original distinct meaning, and "eligible couple" is now the universally preferred term.

---

### **Comparison Table: Eligible Couple vs. Target Couple**

| **Feature** | **Eligible Couple** | **Target Couple** |
| :--- | :--- | :--- |
| **Definition** | A currently married couple with the wife in the reproductive age (15–45 years). | A high-priority subgroup *within* eligible couples, historically having 2–3 living children. |
| **Primary Goal** | To offer a "Cafeteria Choice" of temporary spacing and permanent methods to all. | To intensively direct family planning, specifically permanent sterilization. |
| **Current Usage** | **Highly Relevant.** It is the standard term used in national health surveys and public health planning. | **Obsolete.** The term has lost its original meaning as FP now targets newly weds for spacing too. |
| **Data Record** | Recorded in the **"Eligible Couple Register"** maintained at the health sub-center. | No separate register; they were just a priority subset identified from the eligible couple register. |
| **Scope** | Extremely broad (covers newly married couples, couples with 1 child, 2 children, etc.). | Narrow focus originally, but expanded over time, causing it to become redundant. |

---

### **💡 Mnemonic to Remember the Difference!**
> **E.T.** phoned home for Family Planning advice:
> 
> *   **E**ligible = **E**very married woman (15-45 years).
> *   **T**arget = **T**wo or **T**hree kids! *(They were the main "Targets" for permanent sterilization!)*

---

### **🩺 Public Health & Clinical Relevance**
<u>**Calculating the Couple Protection Rate (CPR):**</u> 
The concept of the *eligible couple* is absolutely essential to assess the success of the National Family Planning Programme. It forms the critical **denominator** for calculating the Couple Protection Rate (CPR). 

*   **Formula:** 
    `CPR = (Total number of eligible couples effectively protected by approved FP methods / Total number of eligible couples in the community) × 100`.
*   **Significance:** Demographers agree that to achieve a Net Reproduction Rate (NRR) of 1—the golden standard for population stabilization—the Couple Protection Rate (CPR) in a community *must* exceed 60%. Tracking eligible couples accurately is the only way a Medical Officer at a Primary Health Centre (PHC) can evaluate if this target is being met.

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
