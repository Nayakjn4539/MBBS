---
status: pending
tags: []
subject: Pathology
topic: Acute Viral Infections
up: 268
---

# Coronavirus SARS-COV-2

### Novel Coronavirus SARS-CoV-2 ([[COVID-19]])

#### Introduction and Epidemiology
*   **Origin:** The disease was first detected in **Wuhan, China**, and officially reported to the [[World Health Organization#World Health Organization|World Health Organization]] (WHO) in December 2019.
*   **Global Impact:** By the end of March 2020, the infection had rapidly escalated into a worldwide pandemic, leading to massive health, social, and economic disruptions globally.
*   **Genetics:** Genomic sequencing reveals that the virus is closely related to bat coronaviruses and the original SARS coronavirus.

#### Transmission
*   **Initial Source:** Epidemiologic studies strongly suggest the outbreak originated in a seafood and animal market in Wuhan, pointing to an initial **animal-to-human transmission** event.
*   **Secondary Spread:** Following the initial zoonotic jump, the virus demonstrated highly efficient **person-to-person transmission**.

#### Clinical Features
The clinical manifestations of COVID-19 are highly variable, spanning a broad spectrum:
*   **Mild/Moderate Illness:** The vast majority of infected individuals develop a **flu-like illness** and ultimately recover without severe complications.
*   **Severe Illness:** Can progress to life-threatening respiratory compromise and death.
    *   **Radiology:** Severe cases are frequently associated with the presence of **bilateral ground-glass opacities** on chest imaging.
*   **High-Risk Populations:** Severe and fatal disease occurs most commonly in:
    *   Older individuals.
    *   Patients with underlying **comorbidities** such as [[diabetes mellitus]], chronic obstructive pulmonary disease (COPD), and [[heart failure]].

#### Diagnosis
*   **Molecular Assays:** The rapid determination of the full viral genomic sequence enabled the immediate development of specific **molecular diagnostic assays** (such as PCR testing) to accurately detect the virus as the outbreak evolved.

#### Microscopic Findings
*   **Lung Histology:** Microscopic examination of lung tissue from patients with severe/fatal COVID-19 demonstrates:
    *   **Diffuse alveolar damage (DAD):** The hallmark morphologic lesion associated with acute respiratory distress syndrome.
    *   **Inflammatory Infiltrate:** The inflammation is primarily composed of **mononuclear cells**.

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
