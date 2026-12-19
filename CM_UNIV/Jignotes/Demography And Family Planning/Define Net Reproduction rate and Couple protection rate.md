---
status: Exam2
tags: []
subject: Community medicine
topic: Demography And Family Planning
up: 250
---

# Define Net Reproduction rate and Couple protection rate

### **Net Reproduction Rate (NRR)**

**Definition:** 
**Net Reproduction Rate (NRR)** is defined as the average number of **<u>daughters</u>** that a newborn girl will bear during her entire lifetime, assuming that she experiences the fixed age-specific fertility and mortality rates prevalent in the community.

**Key Characteristics:**
1. **Best Demographic Indicator:** NRR is considered the best indicator for evaluating the long-term impact of the National Family Planning Program.
2. **Accounts for Mortality:** Unlike the Gross Reproduction Rate (GRR), the NRR accounts for the mortality of women before they complete their reproductive span. 
3. **Target of NRR = 1:** An NRR of 1 implies that each generation of women is *exactly* reproducing itself with one daughter. This is equivalent to attaining the **small family (2-child) norm**. 
4. **Population Stabilization:** If NRR < 1, the reproductive performance of the population is below the replacement level, eventually leading to a declining population.

---

### **Couple Protection Rate (CPR)**

**Definition:**
**Couple Protection Rate (CPR)** is defined as the percentage of **<u>eligible couples</u>** (where the wife is in the reproductive age group of 15-45/49 years) who are *effectively protected* against childbirth by one of the approved methods of family planning.

**Key Characteristics:**
1. **Field/Operational Indicator:** While NRR is a long-term impact indicator, CPR is a practical, field-level indicator of the prevalence of contraceptive practice in a community. 
2. **Formula:** 
   *CPR = (Total number of eligible couples protected by approved methods / Total number of eligible couples in the community) x 100*.
3. **Effective Couple Protection Rate (ECPR):** This is a more refined version of CPR that takes into account the *inherent effectivity* of the different contraceptive methods used by the couples.

**Table: Effectivity of Approved Contraceptive Methods (for ECPR Calculation)**

| Contraceptive Method | Effectivity (Weightage) |
| :--- | :--- |
| **Sterilization (Tubectomy/Vasectomy)** | 100% |
| **Oral Contraceptive Pills (OCPs)** | 100% |
| **Intrauterine Devices (IUDs)** | 95% |
| **Barrier Methods (Condoms)** | 50% |

> **Mnemonic for Approved Methods in CPR:** 
> **<u>S</u>**top **<u>I</u>**mpregnating **<u>C</u>**ountless **<u>O</u>**va!
> **S**terilization, **I**UDs, **C**ondoms, **O**ral Pills.

---

### **Relationship Between NRR and CPR**

The relationship between NRR and CPR is the fundamental basis for demographic planning and target setting in community medicine. 

1. **The "60% Rule":** Demographers have established that the demographic goal of population stabilization (NRR = 1) can *only* be achieved if the **Couple Protection Rate (CPR) exceeds 60%**.
2. **Mechanism of Action:** In a community, approximately 50% to 60% of all births in a year are of birth order 3 or more. 
3. **Cutting off Higher-Order Births:** Attaining a 60% CPR is equivalent to cutting off almost all third or higher-order births. This naturally leaves 2 or fewer surviving children per couple.
4. **Dominant Factor:** Therefore, raising the CPR is the most dominant, direct, and actionable factor for a health administrator to reduce the Net Reproduction Rate down to 1.

> [!warning] Diagram Alert
> A flowchart showing: Increased distribution of Contraceptives at Subcenter -> Increases Couple Protection Rate (CPR > 60%) -> Eliminates 3rd and higher-order births -> Achieves 2-child norm -> Reduces Net Reproduction Rate (NRR) to 1 -> Achieves Population Stabilization.

### **Public Health & Clinical Relevance**
As a Medical Officer at a Primary Health Centre (PHC), tracking the CPR in your village is your most immediate feedback tool. You cannot wait a lifetime to measure the NRR of your community. By focusing your ASHA and ANM workers on increasing the distribution of condoms, IUD insertions, and sterilization camps, you immediately drive up the CPR. Once you verify your ECPR has crossed the 60% threshold, you can be mathematically confident that your community is on track to achieve the national demographic goal of NRR = 1.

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
