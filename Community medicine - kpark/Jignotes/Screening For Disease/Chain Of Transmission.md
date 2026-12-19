---
status: pending
tags: []
subject: Community medicine - kpark
topic: Screening For Disease
up: 37.1
Date: 2026-03-18
Time: 18:57
video link:
---
# Chain of Transmission

Chain of Transmission refers to the epidemiological and medical model of an infectious disease that describes how a disease agent spreads from its natural habitat to a vulnerable individual.

> [!Warning] Diagram alert: 
> Flowchart illustrating the three main links of the Chain of Transmission: 
> 1. Reservoir/Source of Infection -> 2. Modes of Transmission -> 3. Susceptible Host

There are three basic and essential links in the chain of transmission:

1. **Reservoir or Source of Infection**
2. **Modes of Transmission**
3. **Susceptible Host**

### 1. Reservoir or Source of Infection
The starting point for the occurrence of any communicable disease is the existence of a reservoir or source.
- **Source of Infection:** The person, animal, object, or substance from which an infectious agent passes or is directly disseminated to the host.
- **Reservoir:** The natural habitat (person, animal, plant, soil, or substance) in which an infectious agent lives, multiplies, and on which it depends primarily for survival and reproduction.

**Types of Reservoirs:**
- **Human Reservoir:** Man is the most important reservoir for human diseases. Humans can be either _cases_ or _carriers_.
    - _Cases:_ Can be clinical (mild, moderate, severe) or sub-clinical (inapparent, covert, missed) or latent.
    - _Carriers:_ An infected person or animal that harbors a specific agent in the absence of discernible clinical disease and serves as a potential source of infection. Epidemiologically, _carriers are more dangerous than cases_ because they escape recognition and spread infection freely. They are classified by type (Incubatory, Convalescent, Healthy), duration (Temporary, Chronic), and portal of exit (Urinary, Intestinal, Respiratory).
- **Animal Reservoir:** Animals acting as reservoirs transmit diseases to humans known as Zoonoses (e.g., Rabies from dogs, Anthrax from cattle).
- **Non-living Reservoir:** Soil and inanimate matter can harbor disease agents (e.g., _Clostridium tetani_ and _Bacillus anthracis_ in soil).

### 2. Modes of Transmission

Infectious agents can be transmitted from the reservoir to a susceptible host via various routes, classified into direct and indirect mechanisms.

**A. Direct Transmission**
> **Mnemonic: D-TICS**
> - **D**irect contact & **D**roplet spread
> - **T**ransplacental
> - **I**noculation
> - **C**ontact with
> - **S**oil

- **Direct contact:** Skin-to-skin or mucosa-to-mucosa contact (e.g., STDs, HIV, Leprosy).
- **Droplet infection:** Direct projection of saliva and nasopharyngeal secretions during coughing, sneezing, or talking (e.g., Tuberculosis, COVID-19, Diphtheria).
- **Contact with soil:** Direct exposure of susceptible tissues to disease agents in soil (e.g., Hookworm, Tetanus).
- **Inoculation into skin or mucosa:** E.g., Rabies virus via dog bite, Hepatitis B via contaminated needles.
- **Transplacental (Vertical):** From mother to fetus (e.g., TORCH infections, Syphilis, Hepatitis B).

**B. Indirect Transmission**

> **Mnemonic: FAV-UV**
> 
> - **F**omite-borne
> - **A**ir-borne
> - **V**ehicle-borne
> - **U**nclean hands
> - **V**ector-borne

- **Vehicle-borne:** Transmission via water, food, ice, blood, or biological products (e.g., Typhoid, Cholera, Hepatitis A).
- **Air-borne:** Transmission via droplet nuclei or dust particles that remain suspended in air (e.g., Tuberculosis, Measles).
- **Fomite-borne:** Via inanimate articles like towels, drinking glasses, toys, and door handles (e.g., Bacillary dysentery, Eye infections).
- **Unclean hands and fingers:** Fecal-oral transfer due to poor personal hygiene (e.g., Intestinal parasites, Hepatitis A).
- **Vector-borne:** Transmission by an arthropod or living carrier. This can be _mechanical_ (simple carriage on legs/proboscis) or _biological_.

|Type of Biological Transmission|Definition|Examples|
|:--|:--|:--|
|**Propagative**|The disease agent _only multiplies_ in the vector No cyclical change in form|Plague bacilli in rat fleas Yellow fever virus in Aedes mosquitoes|
|**Cyclo-propagative**|The disease agent undergoes _cyclical change_ AND _multiplies_ in the vector|Malarial parasite in Anopheline mosquitoes|
|**Cyclo-developmental**|The disease agent undergoes _only cyclical change_ NO multiplication|Filarial parasite in Culex mosquitoes Guinea worm embryo in Cyclops|

### 3. Susceptible Host
For successful parasitism and the continuation of the disease cycle, four crucial stages must occur in the susceptible host:
1. **Portal of entry:** The agent must find an appropriate way into the body (e.g., respiratory, alimentary, genitourinary tracts, or skin).
2. **Site of election:** The agent must reach specific tissues where it finds optimum conditions for multiplication and survival.
3. **Portal of exit:** The agent must find a way out of the body to reach a new host (if there is no exit, it becomes a "dead-end" infection like Tetanus or Rabies).
4. **Survival:** The organism must survive in the external environment until a new host is found.

### Breaking the Chain of Transmission
Disease control in community medicine relies on identifying the weakest link in the chain and breaking it.
- **Attacking the Reservoir:** Achieved through early diagnosis, notification, isolation, treatment, and quarantine.
- **Interrupting Transmission:** Implementation of a **[[Sanitation barrier]]** (safe water, proper excreta disposal, food hygiene, fly control).
- **Protecting the Susceptible Host:** Augmenting host defense mechanisms via _active immunization_ (vaccines) and _passive immunization_ (immunoglobulins/antisera), alongside improving overall nutrition and lifestyle.

| Component of Chain of Transmission | How to Break the Component (Interventions)                                                                                                         |
| :--------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Infectious agents**              | Disinfection, sterilization, pasteurization, and appropriate treatment/chemotherapy.                                                               |
| **Reservoir**                      | Early diagnosis, notification, isolation, treatment, quarantine, surveillance, and animal reservoir control.                                       |
| **Portal of Exit**                 | Concurrent disinfection of secretions and excretions (sputum, feces, urine), use of face masks, and proper handling of discharges.                 |
| **Mode of Transmission**           | Water treatment, food sanitation, adequate cooking, hand-washing, and vector control measures.                                                     |
| **Portal of Entry**                | Use of mosquito nets and repellents, protective clothing/personal protective equipment (PPE), safe injection practices, and wound care/protection. |
| **Susceptible Host**               | Active immunization (vaccines), passive immunization (immunoglobulins/antisera), chemoprophylaxis, and improving general health/nutrition.         |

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
