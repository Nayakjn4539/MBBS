---
status: pending
tags: []
subject: Community medicine
topic: Genetics And Health
up: 547
---

# What is retrospective genetic counselling

### **Retrospective Genetic Counselling**

**Definition:**
Retrospective genetic counselling is the process of seeking and providing genetic advice *after* a hereditary disorder has already occurred within a family. It is typically offered to couples who report voluntarily after the birth of an affected child. 

**Current Status:**
While prospective genetic counselling (identifying risks *before* a disease occurs) is considered more rewarding, the practical reality is that **most genetic counselling conducted at present is retrospective**. 

#### **Key Indications**
According to WHO surveys, retrospective genetic advice is chiefly sought for the following conditions:

| Category | Examples |
| :--- | :--- |
| **M**ental Deficits | Mental retardation |
| **P**sychiatric | Psychiatric illnesses |
| **C**ongenital | Structural congenital anomalies / birth defects |
| **I**nborn Errors | Inborn errors of metabolism (e.g., Phenylketonuria, Galactosemia) |

> **Mnemonic to remember indications:** **M**y **P**oor **C**hild's **I**llness (*Mental retardation, Psychiatric illnesses, Congenital anomalies, Inborn errors of metabolism*).

#### **Importance and Purpose**
*   **Pedigree Profiling:** Helps in tracing the genetic trait and pattern of inheritance through the family tree.
*   **Risk Estimation:** Calculates the exact statistical probability of the defect appearing in future offspring.
*   **Prevention:** Empowers the parents to make informed reproductive choices to prevent the disorder in further pregnancies.

> [!warning] Diagram Alert
> A standard genetic pedigree chart highlighting an affected child (proband) and a question mark on the next generation to indicate risk assessment for future pregnancies

#### **Methods Suggested to the Couple**
The actual preventive intervention depends heavily on the personal attitudes, religious beliefs, and cultural environment of the couple. The three primary methods suggested under retrospective genetic counselling to prevent the birth of another affected child are:

1.  *<u>**C**ontraception</u>*: Using temporary birth control methods to avoid pregnancy.
2.  *<u>**T**ermination of pregnancy</u>*: Medically aborting the fetus if advanced prenatal diagnosis (like amniocentesis) confirms the genetic defect in a subsequent pregnancy.
3.  *<u>**S**terilization</u>*: Opting for permanent surgical methods (tubectomy or vasectomy) if the couple decides not to have any more children.

> **Mnemonic for methods:** **CTS** $\rightarrow$ **C**ut **T**he **S**upply! (*Contraception, Termination, Sterilization*).

#### **Clinical Relevance & WHO Recommendations**
*   **Public Health Shift:** As infectious diseases and nutritional disorders are increasingly brought under control globally, genetic disorders are emerging as a serious public health burden.
*   **WHO Guidelines:** The World Health Organization strongly recommends establishing dedicated genetic counselling centres in sufficient numbers to tackle this rising burden.
*   **Physician's Approach:** The family is already dealing with the psychological and financial trauma of an affected child. Therefore, the counselling must be strictly *non-directive*. The physician's role is simply to lay out the risks and the options (Contraception, Termination, Sterilization), allowing the couple to make their own independent reproductive decisions.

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
