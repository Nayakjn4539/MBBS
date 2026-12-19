---
status: pending
tags: []
subject: Microbiology
topic: Cvs
up: 496
---

# Kyasanur Forest Disease

### Kyasanur Forest Disease (KFD)

Kyasanur Forest Disease (KFD), commonly known as **Monkey Fever**, is a highly infectious zoonotic disease causing [[viral hemorrhagic fever]]. It was first identified in the Kyasanur Forest of the Shimoga district in Karnataka, India, in 1957.

#### Etiology and Classification
*   **Family:** Flaviviridae
*   **Genus:** [[Dengue|Flavivirus]]
*   **Nature of Agent:** Single-stranded, positive-sense RNA virus.

#### Epidemiology and Transmission Cycle
The disease follows a strict geographic distribution and has a well-defined ecological transmission cycle:
*   **Endemic Region:** Primarily restricted to Southern India (Karnataka), specifically the districts of Shimoga, North Kannada, South Kannada, Chikkamagaluru, and Udupi.
*   **Seasonality:** Incidence peaks during the dry months (January to June) when human activity in the forest increases.
*   **Vector:** The Hard tick or Ixodid tick, primarily *Haemaphysalis spinigera*. Once infected, the ticks remain infected for life.
*   **Reservoir Hosts:** Rodents (rats and mice) and squirrels.
*   **Amplifier Hosts:** Monkeys (macaques and langurs). The virus multiplies exponentially in monkeys, leading to fatal epizootics (hence the name Monkey's disease).
*   **Human Infection:** Humans act as the incidental host or **dead-end host**. There is no human-to-human transmission.

> [!warning] Diagram Alert
> Life cycle and transmission of Kyasanur Forest Disease showing Ixodid tick vector, rodent reservoirs, monkey amplifier hosts, and humans as the dead-end host

#### Clinical Features
KFD typically presents as a **biphasic illness** characterized by an initial hemorrhagic phase followed by a neurological phase in some patients.

| Disease Phase | Timeline | Clinical Manifestations |
| :--- | :--- | :--- |
| **First Stage (Septicemic phase)** | Initial 1–2 weeks | Sudden onset of high-grade [[fever]], frontal headache, and severe myalgia. Accompanied by hemorrhagic symptoms such as [[Vitamin K\|epistaxis]] (nasal bleeding), bleeding from the gums, and [[Upper GI bleeding\|gastrointestinal bleeding]]. |
| **Second Stage (Neurological phase)** | 7–21 days after the first stage | Occurs in a subset of patients. Presents as [[Acute Bacterial Meningitis\|meningoencephalitis]] with severe headache, neck stiffness, mental confusion, and vision disturbances. |

#### Laboratory Diagnosis
Diagnosis is based on the isolation of the virus or detection of specific antibodies and antigens during the acute and convalescent phases of the illness.

*   **Non-specific Findings:** Profound leucopenia, [[Drug Induced Thrombocytopenia|thrombocytopenia]], decreased hematocrit, and albuminuria. CSF abnormalities are seen during the second stage.
*   **Specific Diagnostic Tests:**
    *   **Serology:** IgM ELISA is the most commonly used and reliable method for detecting anti-KFD antibodies.
    *   **Molecular Methods:** Nested RT-PCR and real-time RT-PCR targeting the NS-5 or non-coding regions in serum samples provide early, rapid, and accurate diagnosis.
    *   **Culture:** Virus isolation from blood can be performed during the early febrile phase, though it requires specialized biosafety facilities.

#### Treatment and Prophylaxis
Currently, there is no specific antiviral therapy available for KFD; management is strictly supportive. 

**Supportive Treatment:**
*   Maintenance of hydration and hemodynamic stability.
*   Management of bleeding disorders and neurological symptoms.

**Vaccination (Killed KFD Vaccine):**
A highly specific vaccine is manufactured at the Haffkine Institute, Mumbai.
*   **Preparation:** Formalin-inactivated chick embryo vaccine.
*   **Target Population:** Recommended for individuals residing in endemic areas (within a 5 km radius of endemic foci) in Karnataka.
*   **Dosage Schedule:** 
    *   **Primary series:** Two doses given at an interval of 2 months.
    *   **Boosters:** First booster at 6–9 months, followed by subsequent boosters every 5 years.

> **Mnemonic for Kyasanur Forest Disease: KFD TICK**
> **K** - **K**arnataka (Endemic region)
> **F** - **F**lavivirus / **F**ormalin-killed vaccine
> **D** - **D**ead-end host (Humans) / **D**iphasic illness
> **T** - **T**hrombocytopenia / **T**ick-borne (*Haemaphysalis spinigera*)
> **I** - **I**gM ELISA for diagnosis
> **C** - **C**NS involvement (meningoencephalitis in 2nd stage)
> **K** - **K**illed vaccine available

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
