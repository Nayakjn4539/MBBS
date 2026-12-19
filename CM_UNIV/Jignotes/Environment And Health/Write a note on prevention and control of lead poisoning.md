---
status: pending
tags: []
subject: Community medicine
topic: Environment And Health
up: 449
---

# Write a note on prevention and control of lead poisoning

# **Prevention and Control of Lead Poisoning (Plumbism / Saturnism)**

**Agent Factors:** Lead exists in both inorganic forms and organic compounds (such as tetraethyl lead). 

**Sources of Infection/Exposure:**
*   **Occupational:** Foundries, storage battery manufacturing, glass manufacturing, ship building, printing presses, rubber industry, and pottery.
*   **Non-occupational (Environmental):** Automobile exhaust (leaded gasoline), drinking water from lead pipes, and the chewing of lead-based paints on toys or window sills by children.

**Modes of Absorption & Transmission:**
1.  **Inhalation:** This is the _most common route_ for industrial/occupational lead poisoning (dust and fumes).
2.  **Ingestion:** Acquired via contaminated food, water, or unwashed hands. It is especially common in children due to pica (chewing painted toys).
3.  **Skin:** _Only_ organic lead compounds (e.g., tetraethyl lead) can be absorbed through the intact skin, whereas inorganic compounds are not absorbed this way.

### **Clinical Picture (Clinical Relevance)**
*   **Earliest Sign:** Facial pallor.
*   **Haematological:** Microcytic hypochromic anemia with **_Basophilic stippling_** (punctate basophilia) of RBCs.
*   **Oral:** **Burtonian Line**, which is a characteristic blue-black lead sulphide line seen on the gums.
*   **Gastrointestinal:** Severe abdominal colic, obstinate constipation, and profound loss of appetite.
*   **Neurological:** **_Lead Palsy_** (Wrist drop and Foot drop) due to peripheral motor neuropathy. **_Lead encephalopathy_** (more common with organic lead exposure), causing insomnia, delirium, and mental confusion.
*   **In Children:** It causes irreversible brain damage, mental retardation, behavioural disorders, and a severely reduced IQ.

> **💡 Mnemonic for Clinical Features: "LEAD COLIC"**
> **L** - **L**ead line (Burtonian line on gums)
> **E** - **E**ncephalopathy 
> **A** - **A**nemia (Microcytic with basophilic stippling)
> **D** - **D**rop (Wrist drop & Foot drop)
> **C** - **C**olic & Constipation
> **O** - **O**ccupational exposure
> **L** - **L**oss of appetite
> **I** - **I**nsomnia
> **C** - **C**hildren at high risk (low IQ, behavioral issues)

### **Diagnosis of Lead Poisoning**
The diagnosis is primarily based on occupational history, characteristic clinical features, and specific laboratory evaluations.

| Laboratory Parameter | Diagnostic Level / Finding | Clinical Significance |
| :--- | :--- | :--- |
| **Lead in Blood** | > 70 mcg / 100 ml | Clinical symptoms generally appear at this level |
| **Lead in Urine** | > 0.8 mg / Litre | Indicates severe lead exposure and absorption |
| **Coproporphyrin in Urine (CPU)** | > 150 mcg / Litre | _Most useful screening test_ for occupational exposure |
| **Amino Levulinic Acid in Urine (ALAU)** | > 5 mg / Litre | Clear indicator of lead absorption |
| **Peripheral Smear** | Punctate Basophilia | Sensitive parameter of haematological response |

> [!warning] Diagram Alert
> Flowchart illustrating the routes of lead absorption (Inhalation, Ingestion, Skin) and its systemic distribution/accumulation in bones, blood, and soft tissues

### **Prevention and Control Measures**
Lead poisoning is a strictly preventable disease. It has been a _notifiable and compensable_ disease in India since 1924. The primary preventive strategy centers on engineering and medical measures to minimize environmental pollution and safeguard workers.

> **💡 Mnemonic for Prevention: "SPILLED"**
> **S** - **S**ubstitution
> **P** - **P**ersonal protection & hygiene
> **I** - **I**solation
> **L** - **L**ocal exhaust ventilation
> **L** - **L**imits in working atmosphere
> **E** - **E**xamination (periodic medical) & Education
> **D** - **D**ust control (Good housekeeping)

1.  **Substitution:** Replacing lead compounds with less toxic or entirely non-toxic materials wherever possible (e.g., using lead-free paints and unleaded gasoline).
2.  **Isolation:** All industrial processes that give rise to harmful concentrations of lead dust or fumes must be strictly enclosed and segregated from the general workforce.
3.  **Local Exhaust Ventilation:** Installation of adequate exhaust systems to promptly capture and remove lead fumes and dust directly at their source.
4.  **Working Atmosphere Limits:** The concentration of lead in the factory air should be strictly maintained **_below 2.0 mg per 10 cubic meters of air_** (Threshold Limit Value).
5.  **Personal Protection & Hygiene:**
    *   Workers must be provided with and mandated to use approved respirators.
    *   Strict prohibition of eating, drinking, or smoking in workrooms.
    *   Mandatory hand-washing before meals and provision of adequate washing facilities in industries.
6.  **Good Housekeeping (Dust Control):** Floors, benches, and machinery should be continuously kept clean via _wet sweeping_ or vacuum cleaning to prevent lead dust from becoming airborne.
7.  **Periodic Medical Examination:** All exposed workers must undergo regular health check-ups. This includes scheduled laboratory monitoring of blood/urine lead levels, urinary coproporphyrin (CPU), and checking for basophilic stippling. 
8.  **Health Education:** Educating workers aggressively about the hazards of lead and the critical importance of utilizing personal protective equipment.
9.  **Protection of Children (Primordial/Primary Prevention):** Ensuring that toys are manufactured without lead-based paints and actively replacing lead plumbing pipes in households.

### **Treatment / Management**
*   **Immediate Removal:** Stop further exposure and absorption by urgently removing the patient/worker from the toxic environment.
*   **Saline Purge:** Administered to efficiently clear any unabsorbed lead from the gastrointestinal tract.
*   **Chelation Therapy (_Definitive Treatment_):** Specific antidotes such as **_Calcium Disodium EDTA_** or **_D-Penicillamine_** are utilized. These act as chelating agents, binding tightly to the heavy metal and promoting its safe excretion through urine.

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
