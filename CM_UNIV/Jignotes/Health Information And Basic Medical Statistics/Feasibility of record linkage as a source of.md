---
status: pending
tags: []
subject: Community medicine
topic: Health Information And Basic Medical Statistics
up: 579
---

# Feasibility of record linkage as a source of

### **Medical Record Linkage: Concept and Feasibility**

**<u>Definition</u>**
**Record linkage** is the process of bringing together records relating to one individual (or to one family) that originate in different times or places. 
**Medical record linkage** implies the assembly and maintenance of a file containing the most important health-related records for each individual in a population.

> [!warning] Diagram Alert
> Flowchart illustrating the concept of Record Linkage, showing isolated records (Birth, Hospital visits, Marriage, Sickness absence, Death) funneling into one centralized individual database

**<u>Events Commonly Recorded</u>**
For an effective medical record linkage system, the events commonly recorded include:
1. **B**irths
2. **A**dmission and discharge from hospitals
3. **D**eaths
4. **M**arriages
5. **A**bsence from work due to sickness
6. **P**rophylactic procedures
7. **S**ocial services utilization 

*Mnemonic to remember recorded events:* **BAD MAPS**
(**B**irth, **A**dmission, **D**eath, **M**arriage, **A**bsence, **P**rophylaxis, **S**ocial services).

**<u>Applications and Uses</u>**
Because it connects a patient's past and present, record linkage is a particularly suitable method for uncovering epidemiological patterns. Its major applications include:
*   **Measurement of morbidity**.
*   **Chronic disease epidemiology**.
*   **Family and genetic studies**.
*   **Twin studies**.
*   Studying **associations between diseases**, which can hold high etiological significance.

*Mnemonic for Uses:* **M**y **C**at **F**inds **T**wo **A**ssociates!
*   **M**orbidity measurement
*   **C**hronic disease epidemiology
*   **F**amily and genetic studies
*   **T**win studies
*   **A**ssociations between diseases

**<u>Feasibility and Limitations</u>**
While conceptually brilliant, the practical execution of a population-wide record linkage system is highly challenging. 

| **Parameter** | **Feasibility Status** |
| :--- | :--- |
| **Data Volume** | The *main problem* with record linkage is the massive volume of data that continuously accumulates, requiring immense storage and processing capacities. |
| **Scale of Application** | Due to logistical complexities, in actual practice, record linkage has only been applied on a *limited scale* (e.g., restricted to specific twin studies or specific chronic diseases). |
| **Global Feasibility** | At present, establishing a comprehensive record linkage system is *beyond the reach of many developing countries* due to a lack of robust IT infrastructure and resources. |

**<u>Clinical and Public Health Relevance</u>**
In public health administration, record linkage provides a longitudinal view of a patient's life. For example, by linking early prophylactic procedures with later hospital admissions or sickness absences, epidemiologists can easily track the long-term protective efficacy or late-onset side effects of an intervention. For the clinician, it ensures continuity of care, prevents duplicate testing, and reveals critical family or genetic histories that guide immediate treatment.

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
