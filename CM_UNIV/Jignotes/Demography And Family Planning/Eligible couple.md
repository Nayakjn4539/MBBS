---
status: pending
tags: []
subject: Community medicine
topic: Demography And Family Planning
up: 277
---

### **Eligible Couple**

**Definition**
An **eligible couple** is defined as a *currently married couple* wherein the wife is in the reproductive age group, which is generally assumed to lie between the ages of **15 and 45 years**. 

**Epidemiological Statistics in India**
*   **Prevalence**: There are approximately **150 to 180 eligible couples per 1000 population** in India.
*   **Age Distribution**: About **20%** of all eligible couples are found in the younger age group of **15–24 years**.
*   **Annual Addition**: On an average, **2.5 million** new couples join the reproductive age group every year in the country.

**Categorization of Eligible Couples**
To effectively deliver Family Planning (FP) services and prioritize interventions, eligible couples are categorized based on the number of living children they currently have:

| Category | Description | Remarks / Priority |
| :--- | :--- | :--- |
| **Category 1** | Couples with **two or more** children | Highest priority group (Target couples); Permanent family planning methods (Vasectomy/Tubectomy) are advised. |
| **Category 2** | Couples with **one** child | Advised on spacing methods (Condoms, IUDs, Oral pills). |
| **Category 3** | Couples with **no** child | Educated on delaying the first child and safe periods. |

> **💡 Mnemonic for Categories:** 
> **"T-O-N"** of couples need family planning:
> **T**wo or more children (Cat 1)
> **O**ne child (Cat 2)
> **N**one / No child (Cat 3)

**Target Couple vs. Eligible Couple**
*   **Target Couple (Historical Context)**: Previously, the term *target couple* was strictly applied to couples who had **2 to 3 living children**. Family planning initiatives were largely directed at such couples to motivate them for terminal methods (sterilization).
*   **Modern Shift**: The definition of a "target couple" has gradually been enlarged to include families with one child or even newly married couples. This is to develop acceptance of the idea of family planning and spacing from the earliest possible stage. 
*   In effect, the term *target couple* has lost its original meaning, and **"eligible couple"** is now the more widely used and accepted term.

**The Eligible Couple Register**
*   It is a **basic document** used for organizing and executing Family Planning work in the community.
*   **Location**: It is maintained at the **Subcentre** level.
*   **Maintenance**: It is the responsibility of the health functionary (such as the Multipurpose Health Worker Female / ANM) to regularly update this register for the area falling within her jurisdiction.

**Public Health & Clinical Relevance**
*   **Target for Services**: Eligible couples are the primary target demographic in need of contraception and family welfare services.
*   **Couple Protection Rate (CPR)**: The success of the National Family Planning Programme is evaluated using the CPR, which is defined as the percentage of *eligible couples* who are effectively protected against childbirth by one of the approved methods of family planning (e.g., condoms, oral pills, IUDs, or sterilization).
*   **Demographic Goals**: Demographers assert that a Net Reproduction Rate (NRR) of 1 (a stable population) can only be achieved if the CPR among eligible couples exceeds **60%**.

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
