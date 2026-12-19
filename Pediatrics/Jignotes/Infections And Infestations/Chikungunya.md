---
status: pending
tags: []
subject: Pediatrics
topic: Infections And Infestations
up: 210
---

# Chikungunya

Chikungunya is a resurgent, mosquito-borne acute viral illness that was once primarily endemic in Africa but is now a global concern. The term "chikungunya" translates to "bending up of body," which describes the characteristic stooped posture of patients suffering from severe [[arthritis]] associated with the disease.

> [!warning] Diagram Alert
> Transmission cycle of Chikungunya virus between Aedes mosquito and human host

#### Etiology and Transmission
*   **Causative Agent:** Caused by an **Alphavirus**, which is an insect-borne RNA virus.
*   **Vector:** Transmitted to humans through the bite of an infected **Aedes aegypti mosquito**.
*   **Vector Behavior:** The *[[Medical Entomology Mosquitoes|Aedes aegypti]]* mosquito characteristically bites during the daytime.

#### Clinical Features
The presentation is highly characteristic and usually allows for a strong clinical suspicion during outbreaks.
*   **Acute Fever:** Sudden onset of high-grade [[fever]]. 
*   **Joint Involvement:** Severe, debilitating arthralgia and arthritis, which is the hallmark of the disease and causes the typical "bending up" posture. 

> **Mnemonic: CHIK**
> **C**hloroquine used for severe arthritis
> **H**igh fever (acute onset)
> **I**nsect-borne (day-biting *Aedes aegypti*)
> **K**nee and joint pain (severe polyarthralgia)

#### Diagnosis
During an epidemic, the diagnosis is largely clinical. However, laboratory investigations are required for definitive confirmation and to rule out concurrent infections like Dengue or Malaria.

| Investigation Modality | Turnaround Time | Remarks |
| :--- | :--- | :--- |
| **[[Dengue\|RT-PCR]]** | 1–2 days | Detects viral RNA; highly specific in the early acute phase. |
| **Serology** | 2–3 days | Detects virus-specific antibodies; preferred after the first few days of symptom onset. |
| **Virus isolation** | 1–2 weeks | Definitive standard, but time-consuming; usually restricted to specialized reference laboratories. |

#### Treatment
There is no specific antiviral therapy available for Chikungunya. The mainstay of treatment is purely symptomatic and supportive.
*   **Symptomatic Care:** Adequate hydration, rest, and management of fever.
*   **Pain Management:** 
    *   **NSAIDs** (Non-steroidal anti-inflammatory drugs) are heavily relied upon to manage the severe arthralgia and arthritis.
    *   **[[Chloroquine]]** is frequently used as an anti-inflammatory agent to combat severe or refractory arthritis that persists after the acute phase.

#### Prevention
Prevention hinges entirely on vector control and avoidance of mosquito bites.
*   **Personal Protection:** Use of **insect repellents**, mosquito nets, and wearing full-sleeve clothing.
*   **Vector Control:** Eliminating stagnant water sources where the **Aedes aegypti mosquito** breeds, and using indoor residual sprays when appropriate.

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
