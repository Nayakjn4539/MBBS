---
status: pending
tags: []
subject: Community medicine
topic: Demography And Family Planning
up: 272
---

# Explain a) Eligible Couple b) Target couple

### **a) Eligible Couple**

**Definition**
An **Eligible Couple** refers to a *currently married* couple wherein the wife is in the reproductive age group, which is generally considered to be between **15 and 45 years** (or 15–49 years). 

**Key Epidemiological Statistics**
*   **Prevalence:** There are approximately **150 to 180 eligible couples per 1000 population** in India.
*   **Vulnerable Group:** About **20%** of eligible couples are found in the younger age group of **15–24 years**.
*   **Total Numbers:** As of early estimates (1999), there were about 168 million eligible couples in India, with around 2.5 million couples joining this reproductive group every year.

**Public Health & Clinical Relevance**
*   **Target Audience:** These couples are the primary group in need of family planning and maternal and child health (MCH) services.
*   **Eligible Couple Register:** This is a basic, fundamental document used for organizing family planning work at the grass-root level. 
    *   It is maintained and regularly updated by the **Multipurpose Health Worker Female (ANM)** at the **Sub-centre level**.
*   **Indicator Denominator:** The total number of eligible couples serves as the denominator for calculating the **Couple Protection Rate (CPR)** and the **Effective Couple Protection Rate (ECPR)**.

---

### **b) Target Couple**

**Definition**
A **Target Couple** is a specific priority sub-group *within* the eligible couples. Traditionally, the term was applied to couples who have **completed their family**—having **2 to 3 living children**—and were primarily targeted for permanent terminal methods of family planning (sterilization).

**Evolution of the Concept**
*   **Broadening of the Scope:** Over time, the definition of a "target couple" was gradually enlarged to include families with only one child or even *newly married couples*. 
*   **Shift in Focus:** This shift occurred to develop the acceptance of family planning (especially spacing methods) from the earliest possible stage of marriage.
*   **Current Status:** Because family planning is now universally directed at all reproductive couples (spacing for newly married, terminal for those with completed families), the term "target couple" has largely lost its original restrictive meaning. In modern community medicine, the broader term **"eligible couple"** is more widely and accurately used. 

---

### **Summary Differences: Eligible Couple vs. Target Couple**

| Feature | Eligible Couple | Target Couple (Traditional) |
| :--- | :--- | :--- |
| **Basic Definition** | Wife in reproductive age (15-45/49 years) & currently married. | Eligible couple with **2 to 3 living children**. |
| **Primary Goal** | Needs family planning services (spacing or limiting). | Needs limiting/permanent family planning services. |
| **Scope** | Broader (includes all married reproductive-age women). | Narrower (specifically those who have completed family size). |
| **Current Usage** | Widely used; forms the basis of the "Eligible Couple Register". | Obsolete; term has lost its original meaning. |

> [!warning] Diagram Alert
> A concentric circle diagram or flowchart showing the relationship between General Population -> Eligible Couples (Wife 15-45 yrs) -> Target Couples (2-3 living children), highlighting that Target Couples are a subset of Eligible Couples.

---

### **Mnemonics for Easy Recall**

**Mnemonic for Eligible Couple criteria: M.A.R.R.I.E.D**
*   **M** – **M**arried currently
*   **A** – **A**ge of wife is 15–45 years
*   **R** – **R**eproductive age group
*   **R** – **R**egister maintained at Sub-centre
*   **I** – **I**ndia has 150-180 per 1000 population
*   **E** – **E**valuated for Couple Protection Rate
*   **D** – **D**emand for Family Planning services

**Mnemonic for Target Couple definition: T.A.R.G.E.T**
*   **T**wo **A**nd **R**eady to **G**et **E**ffectively **T**ied *(Meaning: 2-3 living kids, ready for sterilization!)*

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
