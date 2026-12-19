---
status: pending
tags: []
subject: Pharmacology
topic: Antipsychotics
up: 470
---

# Paliperidone

### Overview and Classification
Paliperidone is a second-generation or atypical antipsychotic agent used primarily in the treatment of [[schizophrenia]] and other psychotic disorders. Pharmacologically, it is the major active metabolite of [[risperidone]] (specifically, 9-hydroxyrisperidone) and shares a very similar pharmacodynamic profile, acting primarily as an antagonist at dopamine D2 receptors and serotonin 5-HT2A receptors.

> [!warning] Diagram Alert
> Flowchart illustrating the hepatic metabolism of risperidone into its active metabolite paliperidone, and their shared receptor targets in the central nervous system

### Pharmacokinetics and Absorption
Unlike many other antipsychotic drugs where food has minimal impact on absorption, the gastrointestinal absorption of oral paliperidone is significantly altered by food intake. 

*   **Food Effect:** The absorption of oral paliperidone is substantially *increased* when taken with food. (Note: This characteristic is shared with only a few other antipsychotics, namely [[ziprasidone]] and lurasidone).
*   **Metabolism:** Because it is already an active metabolite, it undergoes limited hepatic metabolism compared to its parent drug, risperidone.

### Formulations and Administration
A major clinical advantage of paliperidone is the availability of extended-duration delivery systems, particularly its long-acting injectable formulations (LAIs).

#### Long-Acting Injectable (LAI) Formulations
Paliperidone palmitate is a widely utilized LAI designed to ensure consistent drug delivery over extended periods.

| Formulation Type | Dosing Interval | Clinical Application |
| :--- | :--- | :--- |
| **Standard LAI** | Every 4 weeks (1 month) | Standard maintenance therapy for patients stabilized on oral formulations. |
| **Extended LAI** | Every 3 months (12 weeks) | Used in patients who have been adequately treated with the 1-month formulation for at least 4 months. |

### Clinical Utility and Adherence
The development of long-acting injectable formulations like paliperidone palmitate has revolutionized the management of chronic psychotic disorders. 

*   **Target Population:** These LAI formulations are specifically indicated and heavily utilized for outpatients who struggle with medication adherence.
*   **Benefits:** By providing a continuous therapeutic duration of action ranging from 2 to 4 weeks (and up to 12 weeks for extended versions), these injections eliminate the need for daily oral pill-taking, drastically reducing relapse rates associated with missed doses.

### Mnemonic for Paliperidone
To remember the key unique characteristics of Paliperidone, remember it is your **PAL**:
*   **P** - **P**almitate formulations (Long-acting injectables lasting 1 to 3 months)
*   **A** - **A**ctive metabolite of risperidone
*   **L** - **L**oves food (absorption is increased with food, unlike most other antipsychotics)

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
