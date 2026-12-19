---
status: pending
tags: []
subject: Community medicine
topic: Principles Of Epidemiology And Epidemiological Methods
up: 90
---

# Define survival rate

### **<u>Definition of Survival Rate</u>**

**Survival rate** is defined as the *proportion of survivors* in a specific group (e.g., patients with a particular disease) who are studied and followed over a specified period of time. In clinical and epidemiological practice, it is most commonly expressed as a **5-year period**. 

#### **<u>Formula</u>**

The standard calculation for a 5-year survival rate is formulated as follows:

| **Metric** | **Calculation** |
| :--- | :--- |
| **Survival Rate (%)** | $\frac{\text{Total number of patients alive after 5 years}}{\text{Total number of patients diagnosed or treated}} \times 100$ |

#### **<u>Key Epidemiological Features</u>**

1. **Reference Point:** The survival period is usually reckoned from the **date of diagnosis** or the **start of the treatment**.
2. **Describes Prognosis:** It is an excellent epidemiological parameter for describing the *prognosis* and expected outcome of certain disease conditions.
3. **Assessment of Therapy:** It serves as a highly reliable **<u>yardstick</u>** for assessing the standards and efficacy of medical therapies and interventions.
4. **Relationship with Case Fatality Rate (CFR):** Survival rate is the exact *complement* of the Case Fatality Rate. Therefore, mathematically:
   * **CFR = 1 – Survival Rate** (or CFR% = 100% - Survival Rate%).

#### **<u>Clinical Relevance</u>**

Survival rates have received special attention in **cancer studies**. For example, when evaluating a new chemotherapy or targeted biological therapy for breast cancer, oncologists rely heavily on the 5-year survival rate to objectively determine if the new intervention prolongs life significantly better than the previous standard of care.

#### **<u>Mnemonic</u>**

To easily remember the core concepts of Survival Rate for your exams, just remember:
**"<u>S</u>uper <u>R</u>ad <u>P</u>atients <u>A</u>lways <u>C</u>heat <u>D</u>eath"**

* **S** & **R**: **S**urvival **R**ate
* **P**: **P**rognosis indicator
* **A**: **A**ssessment of therapy (acts as a yardstick)
* **C**: **C**omplement to Case Fatality Rate (CFR)
* **D**: **D**ate of diagnosis (the starting point for calculation)

> [!warning] Diagram Alert
> A horizontal timeline or flowchart starting at the "Date of Diagnosis / Start of Treatment" moving along a 5-year follow-up axis. At the 5-year mark, the cohort splits into "Alive" (the numerator) and "Deceased," illustrating exactly how the Survival Rate is calculated from the initial total cohort.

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
