---
status: pending
tags: []
subject: Pharmacology
topic: Antipsychotics
up: 461
---

# Loxapine

#### Overview and Classification
*   **Loxapine** is a typical antipsychotic drug used in the management of psychiatric conditions.
*   In the classification of antipsychotic agents, it is usually grouped under "others" along with drugs like **[[pimozide]]**.
*   It is structurally related to **Antidepressant Drugs**. 
*   A key pharmacological feature is that its active metabolite is **[[amoxapine]]**, which is utilized clinically as an **antidepressant drug**. 

#### Pharmacokinetics and Administration
*   **Metabolism:** Following administration, loxapine is metabolized into several active metabolites, most notably **amoxapine**. 
*   **Inhaled Formulation:** In addition to conventional routes, there is an **inhaled form of loxapine** designed for acute administration. 
*   **Onset of Action:** The inhaled formulation is highly rapid, generating **peak plasma levels** within just 2 minutes of administration.

#### Dosage and Pharmacological Profile
Based on its relative clinical activity compared to other neuroleptic drugs, loxapine demonstrates the following profile:
*   **Typical Antipsychotic Dose:** 20–50 mg/day.
*   **Extrapyramidal symptoms (EPS):** Moderate risk (++).
*   **Sedative effect:** Mild risk (+).
*   **Hypotensive effect:** Moderate risk (++).
*   **Antiemetic effect:** Mild activity (+).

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
