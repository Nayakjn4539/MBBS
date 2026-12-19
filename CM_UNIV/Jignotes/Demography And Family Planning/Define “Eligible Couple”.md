---
status: pending
tags: []
subject: Community medicine
topic: Demography And Family Planning
up: 268
---

# Define “Eligible Couple”

### **<u>Eligible Couple</u>**

An **<u>eligible couple</u>** refers to a *currently married couple* wherein the wife is in the reproductive age group, which is generally assumed to lie between **15 and 45 years**. 

#### **Key Demographic Statistics**
*   **Prevalence:** There are approximately **150 to 180 eligible couples per 1000 population** in India.
*   **Younger Cohort:** About **20%** of all eligible couples are found in the younger age group of **15–24 years**.
*   **Annual Addition:** On average, **2.5 million new couples** join the reproductive group every year in India.

> [!warning] Diagram Alert
> A pie chart showing the demographic distribution of eligible couples (150-180 per 1000 population) and highlighting the 20% proportion that lies in the 15-24 young adult age group

#### **Eligible Couple Register**
Tracking these couples is the backbone of the National Family Welfare Programme.
1.  **Location:** The register is maintained at the **Sub-centre level**.
2.  **Responsibility:** It is the primary responsibility of the Female Multipurpose Health Worker (*MPW-F or ANM*) to maintain and update this register regularly. ASHA workers also assist the Anganwadi workers and ANMs in updating the list of eligible couples in the village.
3.  **Purpose:** It serves as the basic document for organizing family planning work, estimating contraceptive needs, and providing maternal and child health (MCH) services.

#### **"Eligible Couple" vs. "Target Couple"**
| Feature | Eligible Couple | Target Couple |
| :--- | :--- | :--- |
| **Definition** | Any currently married couple with the wife aged 15-45 years. | Originally applied to couples who already had **2–3 living children**. |
| **Primary Focus** | Comprehensive family planning (spacing and limiting). | Primarily targeted for terminal/limiting methods (sterilization). |
| **Current Usage** | Universally accepted and actively used term in demography and public health today. | An obsolete term. Its scope was gradually enlarged to include couples with one child or newlyweds, causing it to lose its original meaning. |

#### **Mnemonic to Remember "Eligible Couple"**
Just remember they need our **C.A.R.E.**!
*   **C** - **C**urrently married couple.
*   **A** - **A**ge of the wife is between 15 and 45 years.
*   **R** - **R**egister is maintained at the Sub-centre by the ANM.
*   **E** - **E**stimated at 150 to 180 per 1000 population.

#### **Public Health & Clinical Relevance**
Identifying and tracking eligible couples is the foundational step for calculating the **Couple Protection Rate (CPR)**—the percentage of eligible couples effectively protected against childbirth by approved family planning methods. By assessing the eligible couples, health administrators can identify the *unmet need for family planning*. Demographers emphasize that the ultimate demographic goal of a **Net Reproduction Rate (NRR) of 1** can only be achieved if the Couple Protection Rate among these eligible couples exceeds **60%**.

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
