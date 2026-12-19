---
status: pending
tags: []
subject: Dermatology
topic: Bacterial Infections
up: 60
---

# Tularemia

**Etiology and Epidemiology**
*   **Pathogen:** Caused by *[[Francisella tularensis]]*, a gram-negative bacillus.
*   **Geographic Distribution:** Prevalent in the western and southern United States, Japan, Russia, and other countries in the Northern Hemisphere.
*   **Transmission:**
    *   **Vectors:** Bites of infected deer flies or [[ticks]].
    *   **Animal Contact:** Handling infected wild rabbits, posing a high occupational risk for butchers, hunters, and cooks. Occasionally acquired from cat bites if the cat previously bit an infected rabbit.
    *   **Environmental:** Exposure to polluted water contaminated by infected rodent carcasses.
    *   *Note:* There is no documented person-to-person spread of the infection.

**Clinical Classification and Features**
The clinical presentation of tularemia is categorized into six distinct types depending on the route of inoculation and systemic involvement. 

*Mnemonic to remember the clinical types of Tularemia:* **POGOUT**
*   **P**neumonic
*   **O**culoglandular
*   **G**landular
*   **O**ropharyngeal
*   **U**lceroglandular
*   **T**yphoidal

| Clinical Type | Key Characteristics |
| :--- | :--- |
| **Ulceroglandular tularemia** | The early stages are marked by headache, anorexia, vomiting, and articular or muscular pains. A continuous fever ranging from 102 to 104°F occurs, which later shows morning remissions before falling by lysis to normal. |
| **Typhoidal tularemia** | No known site of inoculation, local sore, or adenopathy is present. It presents with persistent fever, malaise, and significant [[Inflammatory Bowel disease#Gastrointestinal Symptoms\|gastrointestinal symptoms]]. |
| **Oculoglandular tularemia** | Characterized by primary [[conjunctivitis]] accompanied by the enlargement of regional lymph nodes. |
| **Pneumonic tularemia** | The most severe form of the disease; occurs rarely and is mostly seen in laboratory workers. |
| **Oropharyngeal tularemia** | Acquired via the ingestion of infected and inadequately cooked meat. |
| **Glandular tularemia** | Features enlargement of regional lymph glands followed by generalized involvement, with no primary lesion at the site of infection. |

**Associated Cutaneous and Systemic Manifestations**
*   Toxic skin lesions can appear during the disease course, presenting as macular, papular, vesicular, or petechial exanthems.
*   **[[Erythema multiforme]]** and **[[erythema nodosum]]** often occur.
*   The primary ulcer of ulceroglandular tularemia closely simulates the chancre of [[sporotrichosis]], making it a key element in the differential diagnosis.

> [!warning] Diagram Alert
> Flowchart illustrating the transmission pathways of Francisella tularensis from animal reservoirs and insect vectors to humans, and the resulting clinical subtypes based on the route of entry

**Histopathology**
The microscopic features of tularemia are predominantly those of a granuloma.
1.  **Central Core:** Characterized by central necrosis and liquefaction, accompanied by robust polymorphonuclear leukocyte infiltration.
2.  **Middle Zone:** Massing of [[Mechanisms maintining Fluidity of Blood|endothelial cells]] and the formation of giant cells occur within a tuberculoid granulomatous zone.
3.  **Peripheral Zone:** Surrounded by a dense third zone composed of [[lymphocytes]].
4.  Small secondary lesions may develop, pass through identical stages, and tend to fuse with the primary lesion.

**Diagnosis**
Diagnosis requires a high index of clinical suspicion alongside specific laboratory techniques, as routine culture media do not support the growth of the organism.
*   **Direct Smear:** Staining exudate smears with a specific fluorescent antibody.
*   **Culture:** Requires special media containing **cystine glucose blood agar** or other selective media.
*   **Animal Inoculation:** Intraperitoneal inoculation of guinea pigs with sputum, bronchial or gastric washings, blood, or exudate from draining lymph nodes.
*   **Serology:** Specific agglutinins appear in the blood serum after the first week of illness in typhoidal types. The agglutination titer becomes positive in the majority of patients after 2 weeks of illness. A fourfold rise in titer, or a single convalescent titer of 1:160 or greater, is diagnostic of past or current infection.
*   **Molecular Methods:** [[Molecular Diagnostics|Polymerase chain reaction]] (PCR) is successful in identifying the infectious agent.

**Prevention and Management**
*   **Personal Protective Equipment:** Butchers, hunters, cooks, and others who dress wild rabbits should wear protective gloves.
*   **Food Safety:** Thorough cooking destroys the infection in a rabbit, rendering the infected animal harmless as food.
*   **Vector Control:** Ticks should be removed promptly, and the use of tick repellents is of value for people with occupations requiring frequent exposure.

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
