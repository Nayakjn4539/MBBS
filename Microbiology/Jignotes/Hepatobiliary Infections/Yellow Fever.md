---
status: pending
tags: []
subject: Microbiology
topic: Hepatobiliary Infections
up: 535
---

# Yellow Fever

### Etiology and Classification
*   **Agent:** Yellow fever virus
*   **Family:** Flaviviridae
*   **Genome:** Single-stranded, positive-sense RNA, enveloped, icosahedral virus.
*   **Historical Note:** It is the first human disease proven to be of viral origin.

### Epidemiology
*   **Endemic Regions:** Highly endemic in West Africa and Central South America.
*   **Indian Scenario:** Not found in India, despite the widespread presence of its vector.
*   **Mortality:** High mortality rate (>20%), especially among children and the elderly in severe cases.

### Transmission and Life Cycle
*   **Vector:** Primarily transmitted by the bite of infected female [[Medical Entomology Mosquitoes|Aedes aegypti]] mosquitoes (and sometimes Aedes albopictus). 
*   **Transmission Cycles:** Maintained in nature by replicating alternately in an arthropod vector and a vertebrate host.

| Feature | Jungle Cycle (Sylvatic) | Urban Cycle |
| :--- | :--- | :--- |
| **Primary Host** | Monkeys | Humans |
| **Vector** | Forest mosquitoes | Aedes aegypti |
| **Transmission** | Animal-to-mosquito-to-human (accidental) | Human-to-mosquito-to-human |

> [!warning] Diagram Alert
> Flowchart illustrating the Jungle and Urban transmission cycles of Yellow Fever

### Pathogenesis and Clinical Manifestations
**Incubation Period:** 3 to 6 days.
The clinical course typically presents in stages:

**1. Early Stage (Febrile Illness)**
*   Acute onset of fever, chills, headache, dizziness, myalgia, and backache.
*   Followed by nausea, vomiting, and relative bradycardia.
*   The patient is highly viremic during this stage and serves as a source of infection for mosquitoes.

**2. Severe Stage (Hepatobiliary & Hemorrhagic Phase)**
A significant proportion of infections progress to a severe form characterized by:
*   **Liver Involvement (Hepatitis):**
    *   Presents with clinical [[jaundice]].
    *   **Histopathology:** Characterized by mid-zonal necrosis of the liver.
    *   **Inclusion Bodies:** Presence of Councilman bodies (eosinophilic apoptotic hepatocytes) and Torres bodies (intranuclear inclusions inside hepatocytes).
*   **Hemorrhagic Manifestations:** Bleeding into the skin, mucous membranes, and gastrointestinal tract due to platelet dysfunction and hepatic damage.
*   **Renal Dysfunction:** Can lead to renal failure.
*   **Neurological Involvement:** [[Arboviral Encephalitis|Encephalitis]] occurs, though very rarely.

*Mnemonic to remember Yellow Fever Liver Histopathology:*
**"Yellow Councils live in Torres"**
*   **Yellow** = Yellow Fever
*   **Councils** = Councilman bodies
*   **Torres** = Torres bodies

> [!warning] Diagram Alert
> Microscopic image of liver biopsy showing mid-zonal necrosis, Councilman bodies, and Torres bodies

### Laboratory Diagnosis
Diagnostic tests primarily rely on serology and molecular methods:
*   **Antibody Detection:** [[Enzyme-Linked Immunosorbent Assay|ELISA]] to detect specific IgM antibodies in the serum. A fourfold rise in antibody titer between acute and convalescent sera is diagnostic.
*   **Molecular Methods:** [[PCR]] (Polymerase Chain Reaction) to detect viral RNA in blood/serum during the early viremic phase.
*   **Viral Isolation:** Can be attempted from blood during the first few days of illness, though less commonly performed due to the need for specialized facilities.

### Treatment
*   There is no specific antiviral therapy available for Yellow fever.
*   Management is strictly supportive and symptomatic (e.g., fluid and electrolyte replacement, managing bleeding).

### Prevention and Control
**Vaccination**
*   **Yellow Fever 17D Vaccine:**
    *   **Type:** [[Combined Vaccines\|Live attenuated vaccine]].
    *   **Preparation:** Prepared in the allantoic cavity of a chick embryo.
    *   **Contraindication:** Contraindicated in individuals with an egg allergy.
    *   **Efficacy:** Highly effective, providing long-lasting immunity. A certificate of yellow fever vaccination is valid for 10 years.
*   *Historical Note:* An older, mouse brain-derived inactivated vaccine (Dakar vaccine) was historically used but discontinued because it was encephalitogenic.

**Vector Control**
*   Elimination of breeding sites for Aedes aegypti in urban areas.
*   Use of insecticides, mosquito nets, and protective clothing.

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
