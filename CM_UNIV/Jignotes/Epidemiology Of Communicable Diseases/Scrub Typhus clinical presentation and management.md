---
status: Exam2
tags: []
subject: Community medicine
topic: Epidemiology Of Communicable Diseases
up: 145
---

# Scrub Typhus clinical presentation and management

### Scrub Typhus (Tsutsugamushi Fever / Mite Typhus)

**Scrub Typhus** is an acute, febrile, infectious disease caused by a rickettsial organism. It is the most widespread rickettsial disease and is primarily an occupational or recreational hazard for those working in scrubby terrain, forests, and semi-desert areas.

---

#### 1. Epidemiological Determinants
*   **Causative Agent:** *Rickettsia tsutsugamushi* (also referred to as *Orientia tsutsugamushi* or *R. orientalis*).
*   **Natural Host & Reservoir:** The true reservoir of infection is the **Trombiculid mite** (*Leptotrombidium deliense* and *L. akamushi*). Wild rodents (field mice, rats, shrews) also play a role in the mite-rodent-mite transmission cycle.
*   **Vector:** Trombiculid mite. 

> **Mnemonic to remember the vector and agent:** 
> "*Mites go for Tsu-Tsu in the Scrubs*".
> (*Mite* = Vector, *Tsu-Tsu* = *R. tsutsugamushi*, *Scrubs* = Scrub Typhus)

#### 2. Mode of Transmission
*   **Mite Bite:** The nymph and adult stages of the mite are free-living in the soil and do not feed on vertebrates. It is the **larval stage (chigger)** that acts as an ectoparasite, feeding on vertebrate hosts and transmitting the rickettsiae.
*   **Transovarial Transmission:** The infection is maintained in nature by passing from one generation of mites to the next through the ova.
*   **Risk of Human-to-Human Transmission:** **None.** The disease is *not* directly transmitted from person to person. Humans are accidental, dead-end hosts.

> [!warning] Diagram Alert
> Transmission cycle of Scrub Typhus showing Mite-Rodent-Mite cycle and the accidental transmission to Humans via larval chigger bite

#### 3. Incubation Period
*   **Average:** 10 to 12 days.
*   **Range:** 5 to 21 days.

#### 4. Clinical Picture
The clinical presentation resembles epidemic typhus but has a few distinct, pathognomonic features.

*   **Sudden Onset:** High-grade fever (104°–105°F) accompanied by severe chills.
*   **Constitutional Symptoms:** Intense headache, malaise, and profound prostration.
*   **Eschar (*Hallmark Sign*):** A punched-out ulcer covered with a blackened, necrotic scab. This forms at the site of the mite bite and is a massive clinical clue.
*   **Skin Rash:** A macular or maculopapular rash typically appears around the **5th day of illness**.
*   **Systemic Signs:** Generalized lymphadenopathy and lymphocytosis are very common.

> **Mnemonic for Clinical Presentation: "C-H-A-R-M-E-D"**
> *   **C**hills
> *   **H**igh-grade fever
> *   **A**denopathy (Generalized)
> *   **R**ash (Macular, 5th day)
> *   **M**alaise & Myalgia
> *   **E**schar (Black necrotic scab at bite site)
> *   **D**isease of the scrub/jungle

#### 5. Diagnosis
*   **Weil-Felix Reaction:** This serological test is strongly **positive with the *Proteus* strain OXK**. *(Note: It may be unreliable in early stages and is positive in only about 50% of cases).*
*   **Animal Inoculation:** The diagnosis can be definitively confirmed by inoculating the patient's blood into mice and isolating the organism. 

*Clinical Relevance:* Always look for the **Eschar** during physical examination in a patient presenting with an acute febrile illness of unknown origin, especially if they have a history of recent travel to rural, forested, or scrubby areas.

#### 6. Management and Treatment
*   **Drug of Choice (DOC):** **Tetracycline** is the drug of choice. Long-acting antibiotics like doxycycline have also made single-dose or short-course treatments highly effective.
*   **Prognosis:** With proper and timely antibiotic therapy, the mortality rate drops to virtually nil.

#### 7. Vaccination
*   **No effective vaccine** currently exists for scrub typhus. 

#### 8. Prevention and Control
Prevention relies heavily on vector control and personal protection, as immunization is not an option.

*   **Vector Control:**
    *   Clearing the vegetation and shrubs where rats and mice live.
    *   Application of residual insecticides (such as lindane or chlordane) to the ground and vegetation in endemic pockets.
*   **Personal Prophylaxis:**
    *   Avoid sitting or lying directly on infected grass or scrubby terrain.
    *   Impregnating clothes and blankets with miticidal chemicals, such as **benzyl benzoate**.
    *   Application of effective mite repellents to exposed skin surfaces, such as **diethyltoluamide (DEET)** or **dibutyl phthalate (DBP)**.

---

### Summary Table: Scrub Typhus in the Context of Rickettsial Diseases

| **Disease** | **Causative Agent** | **Vector** | **Reservoir** | **Diagnostic Test (Weil-Felix)** |
| :--- | :--- | :--- | :--- | :--- |
| **Epidemic Typhus** | *R. prowazekii* | Louse | Humans | Positive (OX-19) |
| **Endemic (Murine) Typhus** | *R. typhi* | Rat Flea | Rodents | Positive (OX-19) |
| **<u>Scrub Typhus</u>** | *<u>R. tsutsugamushi</u>* | <u>Trombiculid Mite</u> | <u>Rodents</u> | <u>**Positive (OXK)**</u> |
| **Indian Tick Typhus** | *R. conorii* | Hard Tick | Rodents, Dogs | Positive (OX-19, OX-2) |
| **Q Fever** | *Coxiella burnetii* | None (Airborne) | Cattle, Sheep | Negative |

*Table Reference:,,*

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
