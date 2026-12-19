---
status: Pending
tags: []
subject: Community Medicine
topic: CONCEPT OF HEALTH & DISEASES
up: 1
---

# Enumerate the determinants of health. How environmental and socio-economic conditions act as determinants of health in a community?


Health is multifactorial. It is not just the absence of disease but the result of interactions between various factors known as the **Determinants of Health**. These factors lie both within the individual (intrinsic) and externally in the society (extrinsic).

### Enumeration of Determinants of Health
The major determinants can be classified as follows:

1.  **Biological Determinants:** Genetics, chromosomal anomalies, errors of metabolism.
2.  **Behavioural and Socio-cultural Conditions:** Lifestyle, habits (smoking, alcohol), customs.
3.  **Environment:** Internal and External (Physical, Biological, Psychosocial).
4.  **Socio-economic Conditions:** Economic status, Education, Occupation, Political system.
5.  **Health Services:** Coverage, accessibility, affordability, and quality.
6.  **Aging of the Population:** Chronic diseases, disabilities.
7.  **Gender:** Women's health issues, social status.
8.  **Other Factors:** Information technology, Science, Human rights.

> **Mnemonic for Determinants:**
> **B**ig **B**ad **E**nvironment **S**tops **H**ealth **A**nd **G**rowth
> *   **B**iological
> *   **B**ehavioural
> *   **E**nvironment
> *   **S**ocio-economic
> *   **H**ealth services
> *   **A**ging
> *   **G**ender

---

### Environmental Conditions as Determinants of Health

Hippocrates was the first to relate disease to the environment (climate, water, air). The environment is defined as "all that is external to the individual human host". It is classified into two types:



> [!warning] Diagram Alert
> Interaction of Agent-Host-Environment (The Epidemiological Triad)

---

### Socio-Economic Conditions as Determinants of Health

For the majority of the world's people, health status is determined primarily by their level of socio-economic development.



**Table: Comparison of Health Impact by Socio-Economic Status**

#### Clinical Relevance
*   **Social History:** A physician must take a detailed social history (occupation, housing, income) because a patient living in a slum with poor ventilation cannot be cured of [[Tuberculosis]] by drugs alone; the socio-economic determinant (housing/poverty) must be addressed.
*   **"Causes of the Causes":** Treating a child for diarrhea with ORS is the immediate cure, but addressing the lack of clean water (Physical Environment) and the parents' lack of health education (Socio-economic) prevents recurrence.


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
