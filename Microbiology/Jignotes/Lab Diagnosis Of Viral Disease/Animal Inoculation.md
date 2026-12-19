---
status: pending
tags: []
subject: Microbiology
topic: Lab Diagnosis Of Viral Disease
up: 181
---

# Animal Inoculation

### Animal Inoculation in Viral Diagnosis

**Animal inoculation** is one of the classical methods used for the cultivation and in vivo isolation of viruses. Due to strict ethical issues related to the use of live animals, this method is largely restricted in modern routine diagnostic laboratories, but it remains a vital tool in specific diagnostic and research scenarios.

#### Primary Indications
*   **Diagnostic Use**: Employed for the primary isolation of certain viruses that are fastidious and notoriously difficult to cultivate in standard cell cultures or embryonated eggs.
*   **Research Use**: Utilized extensively to study **viral pathogenesis**, understand **viral oncogenesis**, and conduct **viral vaccine trials**.

#### Choice of Animals
*   **Suckling mice** (or **infant mice**) are the most frequently used animal models for viral isolation because their immature immune systems make them highly susceptible to viral replication.
*   Other animals that may be used for general pathogenicity tests include adult **white mice**, **guinea pigs**, and **rabbits**.

#### Routes of Inoculation
The route of injection depends strictly on the specific tissue tropism of the suspected virus:
1.  **Intracerebral route**: Preferred for neurotropic viruses targeting the central nervous system.
2.  **Intraperitoneal route**: Preferred for systemic or enteric viruses.
3.  Other potential routes: **Subcutaneous route**, **intramuscular route**, and **intravenous route**.

#### Key Viruses Isolated via Animal Inoculation
| Virus Group | Animal Model | Preferred Route | Observation / Histopathological Finding |
| :--- | :--- | :--- | :--- |
| **[[Arboviruses]]** | **Suckling mice** | **Intracerebral route** | Encephalitis; animals are observed for paralysis or death. |
| **Coxsackieviruses** | **Suckling mice** | **Intraperitoneal route** / Intracerebral | Spastic or flaccid paralysis depending on the group (Group A vs B). |
| **[[Rabies virus]]** | **Suckling mice** | **Intracerebral route** | Encephalitis and death; **brain biopsies** show **Negri bodies** and **rabies antigen**. |

*Mnemonic to remember key viruses isolated via animal inoculation*: **ARC**
*   **A** - **Arboviruses**
*   **R** - **Rabies virus**
*   **C** - **Coxsackieviruses**

#### Procedure and Interpretation
1.  **Inoculation**: The processed clinical specimen is injected into the susceptible animal via the appropriate route.
2.  **Observation**: The inoculated animals are continuously observed over days to weeks for characteristic signs of viral disease, such as visible lesions, behavioral changes, physical distress, paralysis, or death.
3.  **Necropsy and Histopathology**:
    *   After the onset of typical clinical signs or post-mortem, the animals are sacrificed.
    *   Target organs (e.g., brain, spinal cord) are carefully harvested.
    *   Tissue sections are subjected to **histological examination** to identify specific viral changes or inclusion bodies (e.g., demonstrating **Negri bodies** inside the neurons for **Rabies virus**).
    *   The isolated virus or viral antigens can further be confirmed using diagnostic tests like direct immunofluorescence on the harvested tissue.

> [!warning] Diagram Alert
> Flowchart demonstrating the step-by-step procedure of animal inoculation from specimen collection, selection of suckling mice, specific route of injection, daily observation for disease signs, to necropsy and histological examination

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
