---
status: pending
tags: []
subject: Community medicine
topic: Screening For Disease
up: 109
---

# Differentiate between screening test and a diagnostic test

### Screening vs. Diagnostic Tests

Understanding the core differences between a screening test and a diagnostic test is fundamental in Community Medicine. Here is the exam-ready breakdown of how they contrast.

> [!warning] Diagram Alert
> A flowchart showing the pathway from an apparently healthy population -> Screening test -> Identification of 'apparently abnormal' individuals -> Diagnostic test -> Confirmation of disease -> Initiation of Treatment

| **Parameter** | **Screening Test** | **Diagnostic Test** |
| :--- | :--- | :--- |
| **Target Population** | Done on **apparently healthy** or asymptomatic individuals. | Done on **sick** individuals or those with specific indications/symptoms. |
| **Application** | Applied to **groups** or entire populations. | Applied to **single individuals** (patients). |
| **Initiative** | The initiative comes from the **investigator** or the health agency providing care. | The initiative comes from the **patient** presenting with a complaint. |
| **Criteria** | Based on **one criterion** or a specific cut-off point. | Based on an evaluation of **multiple signs, symptoms, and laboratory findings**. |
| **Test Results** | Results are **arbitrary and final**. | Diagnosis is **not final**; it is modified in light of new clinical evidence. |
| **Accuracy** | Relatively **less accurate** (sacrifices some accuracy for wide application). | **Highly accurate**. |
| **Cost & Time** | Relatively **cheaper** and **rapid** to perform. | **Expensive** and **time-consuming**, but justifiable to establish a cure. |
| **Basis for Treatment**| **Cannot** be used as a basis for starting treatment. | Used as a **definitive basis** for initiating treatment. |

---

### 🧠 Mnemonic to Remember the Differences

Just remember the word **<u>CAPTAINS</u>**! A good doctor knows a **CAPTAIN** never confuses a quick screen with a deep diagnosis. 

*   **C**ost & Time *(Cheap/Rapid vs. Expensive/Slow)*
*   **A**ccuracy *(Less accurate vs. Highly accurate)*
*   **P**opulation *(Healthy groups vs. Sick individuals)*
*   **T**reatment *(Not a basis for treatment vs. Basis for treatment)*
*   **A**pplication criteria *(Single cut-off vs. Multiple signs/symptoms)*
*   **I**nitiative *(Investigator-driven vs. Patient-driven)*
*   **N**ature of results *(Arbitrary & final vs. Modifiable with new evidence)*
*   **S**tate of the subject *(Asymptomatic vs. Symptomatic)*

---

### 🏥 Clinical Relevance

*   **The Two-Step Strategy:** In clinical and public health practice, a screening test is *never* an endpoint. Anyone who tests positive on a screening test (e.g., an "apparently abnormal" individual) must subsequently undergo a rigorous diagnostic test to confirm the disease before any treatment begins. 
*   *Classic Example:* In the National AIDS Control Programme (NACP), an **ELISA or Rapid test** is used as the highly sensitive *screening test*. However, a patient is only officially diagnosed and started on Antiretroviral Therapy (ART) after a positive **Western Blot Assay**, which serves as the highly specific *diagnostic test*.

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
