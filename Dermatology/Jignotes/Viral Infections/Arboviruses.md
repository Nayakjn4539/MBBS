---
status: pending
tags: []
subject: Dermatology
topic: Viral Infections
up: 88
---
# Arboviruses

Arboviruses (arthropod-borne viruses) are a diverse group of viruses transmitted primarily by vectors such as mosquitoes and ticks. The three major mosquito-borne viral infections with significant mucocutaneous and systemic manifestations are [[Dengue]], [[Chikungunya]], and West Nile Virus.

> [!warning] Diagram Alert
> Flowchart detailing the transmission cycle of arboviruses between their animal reservoirs, mosquito vectors, and human hosts

---

### Dengue Virus

**Etiology and Transmission**
*   **Vector:** Transmitted by the [[Community Medicine/Jignotes/COMMUNICABLE DISEASES/Aedes aegypti index|Aedes mosquito]].
*   **Epidemiology:** Over 100 million cases occur annually worldwide. It is the most common febrile illness in travelers returning from Southeast Asia who develop a [[fever]] within one month.

**Clinical Features**
*   **Incubation Period:** 2 to 15 days following an infectious mosquito bite.
*   **Systemic Symptoms:** Characterized by abrupt onset of high fevers, myalgias, headache, retro-orbital pain, and severe backache. This intense musculoskeletal pain gives it the classic moniker **"breakbone fever"**.
*   **Cutaneous Manifestations:** 
    *   Occurs in approximately 50% of patients, typically appearing between days 3 and 5 of the illness, often just as the fever defervesces.
    *   Presents as a macular eruption or morbilliform eruption that is usually generalized or involves the extremities and trunk.
    *   **Classic Sign:** The lesions are usually confluent and characteristically spare small islands of normal skin, producing an **"islands of white in a sea of red"** appearance.
    *   Facial flushing may be prominent.
    *   The rash is asymptomatic or only mildly pruritic.
*   **Laboratory Findings:** Highly suggestive findings include elevated [[liver function tests]] (averaging 3 times normal), [[Drug Induced Thrombocytopenia|thrombocytopenia]] (platelet count < 100,000/mm³ in 50% of patients), and [[leukopenia]].

**Complications & Severe Disease**
*   The presence of petechiae or cutaneous hemorrhage should immediately raise suspicion for Dengue hemorrhagic fever (DHF) or Dengue shock syndrome (DSS).
*   The classification schema separates the disease into dengue without warning signs, dengue with warning signs, and severe dengue.
*   The fatality rate for severe dengue can be as high as 40%.

**Diagnosis & Management**
*   **Diagnosis:** Detection of dengue-specific IgM in the sera via [[Enzyme-Linked Immunosorbent Assay|ELISA]] (with acute and convalescent seroconversion) or viral RNA detection via [[PCR]] in acute samples. Skin biopsy of the exanthem shows minimal findings and does not predict disease severity. 
*   **Diagnostic Dilemma:** In children, [[dengue fever]] can closely mimic [[Kawasaki disease]].
*   **Prevention/Treatment:** Supportive care. No vaccine is widely effective; vector avoidance is key.

> **Mnemonic for Dengue Presentation: BREAK**
> **B** - Breakbone fever (severe back/muscle pain)
> **R** - Retro-orbital pain
> **E** - Erythema ("islands of white in a sea of red")
> **A** - Abnormal labs (leukopenia, thrombocytopenia, elevated LFTs)
> **K** - Kawasaki disease mimic (in children)

---

### Chikungunya Virus

**Etiology and Transmission**
*   **Vector:** Transmitted by the *Aedes* mosquito.
*   **Epidemiology:** Endemic in Africa, India, Southeast Asia, and the Caribbean, with the name deriving from the Makonde language meaning "that which bends up".

**Clinical Features**
*   **Incubation Period:** 2 to 7 days.
*   **Systemic Symptoms:** Abrupt onset of high fever, headache (70%), and nausea/vomiting (60%).
*   **Musculoskeletal Findings:** Significant joint symptoms ([[arthritis]] and arthralgia) are characteristic, occurring in 40% of patients. It typically causes severe swelling and pain in the small joints of the hands and feet, resulting in a stooped posture. Symptoms may persist for weeks to months.
*   **Cutaneous Manifestations:** 
    *   A nonpruritic morbilliform eruption or macular eruption may appear.
    *   Aphthouslike ulcerations can occur in the oral mucosa, penoscrotal region, and axillary regions.
    *   Post-infection hyperpigmentation is common.
*   **Late Sequelae:** Patients may develop neuropathic acral findings such as [[Raynaud phenomenon]], [[erythromelalgia]], or severe acral coldness.
*   **Laboratory Findings:** [[Lymphopenia]], thrombocytopenia, and elevated liver function tests may be observed in the first week. 

---

### West Nile Virus

**Etiology and Transmission**
*   **Vector:** Transmitted by Culex mosquitoes. 
*   **Reservoir:** The primary animal reservoir is the crow family (crows, ravens, magpies, bluejays).
*   **Pathogen:** A flavivirus endemic in East Africa that has spread globally.

**Clinical Features**
*   **Incubation Period:** 3 to 15 days. 
*   **General Presentation:** Approximately 80% of infected persons are asymptomatic. Symptomatic patients experience a sudden febrile illness with headache, myalgia, arthralgia, [[conjunctivitis]], and pharyngitis.
*   **Cutaneous Manifestations:** About 20% of hospitalized patients develop an exanthem. It is a nonpruritic rash composed of 50-100 poorly defined, erythematous macules (0.5–1 cm) located primarily on the trunk and proximal extremities. It lasts 5-7 days and resolves without scaling.
*   **Severe Complications:** The primary concern is neurologic disease, including meningitis, [[Rabies|encephalitis]], [[seizures]] (in 10% of symptomatic adults), ascending flaccid paralysis (similar to [[poliomyelitis]]), ataxia, and cranial neuropathies (e.g., [[Optic Neuritis]]). Permanent neurologic sequelae are common.

---

### Summary Comparison Table

| Feature | Dengue Virus | Chikungunya Virus | West Nile Virus |
| :--- | :--- | :--- | :--- |
| **Viral Family** | Flavivirus | Alphavirus | Flavivirus |
| **Primary Vector** | *Aedes* mosquito | *Aedes* mosquito | Culex mosquito |
| **Incubation** | 2-15 days | 2-7 days | 3-15 days |
| **Hallmark Symptom** | Breakbone fever (severe myalgia/backache) | Severe polyarthritis / polyarthralgia | Neuroinvasive disease (e.g., encephalitis, flaccid paralysis) |
| **Dermatologic Signs** | "Islands of white in a sea of red", petechiae | Macular eruption, aphthouslike ulcerations | 50-100 faint erythematous macules on trunk |
| **Key Lab Findings** | Thrombocytopenia, leukopenia, elevated LFTs | Lymphopenia, thrombocytopenia | Nonspecific; confirmed by CSF analysis or serology |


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
