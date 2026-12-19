---
status: pending
tags: []
subject: Community medicine
topic: Demography And Family Planning
up: 276
---

# Couple protection rate

### <u>**Couple Protection Rate (CPR)**</u>

**Couple Protection Rate (CPR)** is defined as the percentage of **eligible couples (ECs)** who are effectively protected against childbirth by one of the approved methods of family planning, namely sterilization, intrauterine devices (IUDs), condoms, or oral contraceptive pills (OCPs). 

**Formula for CPR:**
> **CPR** = (Total number of ECs protected by approved methods / Total number of ECs in the community) × 100

#### <u>**Effective Couple Protection Rate (ECPR)**</u>
While CPR counts the sheer number of couples using a method, the **Effective Couple Protection Rate (ECPR)** is a more refined and accurate metric. It calculates the percentage of eligible couples protected *while taking into account the varying effectivity rates* of the different contraceptive methods used.

**Table: Effectivity of Approved Contraceptive Methods (for ECPR Calculation)**

| Contraceptive Method | Effectivity for ECPR |
| :--- | :--- |
| **Sterilization** (Vasectomy/Tubectomy) | **100%** |
| **Oral Contraceptive Pills (OCPs)** | **100%** |
| **Intrauterine Devices (IUDs)** | **95%** |
| **Condoms** | **50%** |

#### <u>**Public Health & Demographic Relevance**</u>
*   **Operational Indicator:** CPR is a highly valuable *functional/operational indicator* of the prevalence of contraceptive practice in a community and the field-level implementation of the National Family Planning Program.
*   **The "60% Rule":** Demographers estimate that to achieve a **Net Reproduction Rate (NRR) = 1** (which is the replacement level), the Couple Protection Rate must exceed **60%**. 
*   **Major Contributor:** In India, *sterilization* alone accounts for over **60%** of the effectively protected couples.

> [!warning] Diagram Alert
> A flowchart showing the sequential demographic impact: Increased Couple Protection Rate (CPR ≥ 60%) ➔ Reduced Total Fertility Rate (TFR < 2.1) ➔ Target Net Reproduction Rate (NRR = 1) ➔ Ultimate goal of Population Stabilization.

#### <u>**National Goals and Current Status**</u>
*   **RCH-II Goal:** Achieve a CPR of **> 65%**.
*   **Current Status:** According to the National Family Health Survey-5 (NFHS-5), the CPR in India has successfully reached **67%**.

#### <u>**Mnemonic to Remember CPR Approved Methods**</u>
To easily recall the four approved methods evaluated under the Couple Protection Rate, remember the word **"COIS"** (like *Coins*):
*   **C**ondoms
*   **O**ral Pills
*   **I**UDs
*   **S**terilization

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
