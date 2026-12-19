---
status: pending
tags: []
subject: Dermatology
topic: Rickettsial Diseases
up: 106
---

# Typhus

### Overview of Rickettsial Diseases

[[Rickettsiae]] are obligate, intracellular, gram-negative bacteria. Their natural reservoirs are blood-sucking arthropods, and they are transmitted to humans via insect inoculation during feeding. The resulting human infections are typically acute febrile illnesses characterized by headache, malaise, prostration, and characteristic skin eruptions. 

The diagnosis of rickettsial diseases is primarily clinical but must be confirmed using indirect fluorescence antibody testing (IFA), Western blot, or [[Recombinant DNA technology and polymerase chain reaction|Polymerase Chain Reaction]] (PCR). Empiric therapy should not be delayed and consists universally of [[Doxycycline]] 100 mg twice daily for 7 days.

> [!warning] Diagram Alert
> Flowchart detailing the clinical approach to a patient presenting with fever, headache, and rash, branching into the specific diagnostic criteria and empiric management of rickettsial diseases.

### The Typhus Group

The Typhus Group comprises three major distinct clinical entities based on the vector and specific infectious agent.

#### Table: Comparison of the Typhus Group

| Disease Feature | Epidemic Typhus | Murine (Endemic) Typhus | Scrub Typhus |
| :--- | :--- | :--- | :--- |
| **Causative Organism** | *Rickettsia prowazekii* | *Rickettsia typhi* | *[[Orientia tsutsugamushi]]* |
| **Vector** | Human body louse | Rat flea / Cat flea | Trombiculid red mite (Chigger) |
| **Primary Reservoir** | Humans, Flying squirrels | Rats, Mice, Opossums | Rodents in scrub vegetation |
| **Characteristic Lesion** | Spreading macular rash | Spreading macular rash | Bite site eschar |
| **Unique Complications** | Digital [[gangrene]] | Usually milder, no gangrene | [[Sensorineural Deafness\|Deafness]], [[Tinnitus]] |

### 1. Epidemic Typhus (Louse-Borne Typhus)

[[Epidemic typhus]] is caused by Rickettsia prowazekii and is transmitted by the human body louse (Pediculus humanus var. corporis). 

*   **Pathogenesis:** The louse harbors the bacteria and defecates while feeding on the human host; the rickettsiae in the feces are then scratched into the skin by the intensely pruritic host. The louse dies 1–3 weeks after infection, meaning there is no transovarial transmission in the vector. 
*   **Reservoirs:** Historically limited to humans, but sporadic cases involve indirect or direct contact with the flying squirrel.
*   **Clinical Presentation:** 
    *   **Prodrome:** Develops about 2 weeks post-infection, characterized by severe chills, fever, aches, and pains.
    *   **Rash:** After 5 days of symptoms, a pink macular eruption develops initially on the trunk and axillary folds. It rapidly spreads to the rest of the body but classically **spares the face, palms, and soles**.
    *   **Complications:** The macular lesions can progress to become hemorrhagic, eventually causing localized gangrene of the fingers, toes, nose, and earlobes.
*   **Prognosis:** High mortality rate of 6–30% during epidemics, with the highest death rates affecting patients over the age of 60.

### 2. Endemic (Murine) Typhus

[[Endemic typhus]] (or Murine typhus) is a zoonotic infection caused by Rickettsia typhi. 

*   **Vectors & Reservoirs:** It is naturally an infection of rats and mice. Sporadic transmission to humans occurs via the rat flea ([[Plague|Xenopsylla cheopis]]) or the cat flea (Ctenocephalides felis). Opossums are also a recognized natural reservoir.
*   **Epidemiology:** It occurs worldwide, but in the United States, it is most frequently reported in the southeastern states bordering the Gulf of Mexico (especially Texas), as well as California and Hawaii. Incidence peaks during the summer and fall in urban settings.
*   **Clinical Presentation:** 
    *   Early symptoms include a sudden fever and severe headache.
    *   Skin manifestations mirror those of epidemic typhus but are significantly less severe. Only about 50% of patients will manifest a visible skin eruption.
    *   Gangrene does not occur.
*   **Diagnosis:** Confirmed by serologic testing utilizing IFA and Western blot. Antibodies are detected in 50% of patients by week one and in nearly all patients by week two.
*   **Treatment:** Identical to epidemic typhus (empiric Doxycycline).

### 3. Scrub Typhus (Tsutsugamushi Fever)

[[Scrub typhus]] is caused by Orientia tsutsugamushi (formerly *Rickettsia tsutsugamushi*).

*   **Vectors & Reservoirs:** Transmitted by the infective larval stage of the trombiculid red mite (commonly known as a chigger). These mites infest wild rodents in transitional scrub vegetation.
*   **Epidemiology:** Endemic to the Far East, including Japan, Korea, Southeast Asia, and Australia. 
*   **Clinical Presentation:** 
    *   **Incubation:** Symptoms manifest approximately 10 days following the mite bite.
    *   **Primary Lesion:** An erythematous papule appears at the bite site (often on the scrotum, groin, or ankle) which becomes indurated. A multilocular vesicle forms, which ruptures to leave a necrotic ulcer covered by an eschar (a black scab surrounded by indurated erythema). 
    *   **Systemic Symptoms:** Fevers, chills, intense headache, and pneumonitis evolve a few days after the eschar forms. 
    *   **Rash:** A generalized erythematous macular eruption begins on the trunk, extends peripherally, and fades within a few days.
    *   **Complications:** Uniquely, deafness and tinnitus complicate roughly 20% of untreated cases. 
*   **Differential Diagnosis:** A necrotic eschar must also raise suspicion for cutaneous anthrax (history of contact with animal products) and brown recluse spider bite.
*   **Treatment:** Standard treatment is Doxycycline. However, in geographic regions with documented reduced susceptibility to tetracyclines (such as Thailand), [[Rifampin]] is the more reliable therapeutic alternative. 

### Helpful Mnemonics

*   **"Scrub Those Mites"** -> **Scrub** Typhus is caused by *O. **T**sutsugamushi* and is transmitted by **Mites** (chiggers).
*   **"Epidemic Problem Louse"** -> **Epidemic** Typhus is caused by *R. **p**rowazekii* and is transmitted by the human body **Louse**.
*   **"Murine Mice Fleas"** -> **Murine** Typhus is associated with **Mice** (and rats) and transmitted by **Fleas**.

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
