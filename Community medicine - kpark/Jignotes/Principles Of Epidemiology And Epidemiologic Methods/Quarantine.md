---
status: pending
tags: []
subject: Community medicine - kpark
topic: Principles Of Epidemiology And Epidemiological Methods
up: 31.5
---

# Quarantine
**Quarantine** is defined as the restriction of activities or limitation of freedom of movement of apparently *well persons or domestic animals* who have been exposed to a communicable disease during its period of communicability. 

The primary objective is to prevent effective contact with unexposed individuals and halt disease transmission during the incubation period if the infection should occur.

#### Etymology and Historical Background
* The term is derived from the Italian word ***'quaranta giorni'***, which literally translates to **40 days**.
* **Origin:** In the 14th century, ships arriving from countries stricken by the **Bubonic Plague** were detained at European ports for exactly 40 days to observe if the disease manifested in the crew or passengers before allowing them entry.

#### Duration of Quarantine
The strict rule for the duration of quarantine is that it must **not be longer than the longest usual incubation period** of the specific disease. 
* *Example:* The quarantine period for Yellow Fever is exactly 6 days, which corresponds to its maximum incubation period.

#### Types of Quarantine
1. **Absolute (or Complete) Quarantine:** The complete limitation of freedom of movement of exposed individuals for a period not exceeding the longest usual incubation period.
2. **Modified Quarantine:** A selective, partial limitation of freedom of movement for contacts, based on presumed susceptibility. *Example:* Excluding exposed children from attending school, or restricting military personnel to their quarters.
3. **Segregation:** The separation of a specific part of a group of persons or domestic animals from others for special consideration, control, or observation. *Example:* Moving susceptible children to the homes of immune persons.

---

### Quarantine vs. Isolation
Students often confuse these two terms. Remember: We quarantine the *exposed*, but we isolate the *infected*.

| **Feature** | **Quarantine** | **Isolation** |
| :--- | :--- | :--- |
| **Target Population** | **Healthy contacts** (exposed persons) | **Sick cases** (infected persons) |
| **Level of Prevention** | **Primary Prevention** (Specific Protection) | **Secondary Prevention** (Treatment) |
| **Duration of Restriction** | Till the **maximum incubation period** | Till clinical recovery (**period of communicability**) |
| **Done for the benefit of** | Other persons around them | The cases themselves |

> [!warning] Diagram Alert
> Flowchart showing the epidemiological divergence: An infected case being directed into Isolation (Secondary Prevention) vs. A healthy exposed contact being directed into Quarantine (Primary Prevention) for the duration of the maximum incubation period

---

### Clinical & Epidemiological Relevance
* **Shift to Active Surveillance:** With modern advancements in early diagnosis, rapid testing, and treatment therapies, the traditional rigid application of quarantine has largely become outdated and replaced by **active surveillance** (where contacts are monitored closely for symptoms without strictly limiting their movement).
* **International Health Regulations (IHR):** Quarantine is still strictly enforced in international travel for specific highly communicable threats. For example, unvaccinated travelers arriving from Yellow Fever endemic zones are quarantined for 6 days. 

---

### Mnemonic to Remember Quarantine
To easily recall the core concepts of Quarantine for your exams, remember the funny acronym **CATCH**:

* **C** - **C**ontacts (Applied only to *healthy* exposed contacts, not cases).
* **A** - **A**bsolute or modified types.
* **T** - **T**ime duration = Maximum Incubation Period.
* **C** - **C**urrently replaced by Active Surveillance.
* **H** - **H**istory dates back to 40 days for the Bubonic Plague.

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
