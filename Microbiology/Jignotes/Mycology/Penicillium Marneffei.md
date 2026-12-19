---
status: pending
tags: []
subject: Microbiology
topic: Mycology
up: 245
---

# Penicillium Marneffei

### Penicillium marneffei (Talaromyces marneffei)

**Overview and Classification**
*   *Penicillium marneffei* (recently reclassified as *Talaromyces marneffei*) is a thermally dimorphic fungus.
*   It is a medically important fungus responsible for causing [[penicilliosis]] (or talaromycosis), primarily acting as an opportunistic pathogen in immunocompromised individuals.

**Epidemiology and Transmission**
*   **Geographic Distribution**: It is highly endemic in South East Asia, including countries like Thailand, Vietnam, and specific regions of India (such as Manipur).
*   **Reservoir**: The organism is primarily found in rural areas and is strongly associated with bamboo rats, which serve as the reservoir of infection.
*   **Mode of Transmission**: Human infection is acquired via the inhalation of conidia from the contaminated environment. There is no direct rat-to-man transmission.

**Pathogenesis and Risk Factors**
*   **Host Susceptibility**: The major risk factor is an underlying immunocompromised state, most notably advanced [[HIV  AIDS|HIV infection]] or [[AIDS]].
*   **Disease Progression**: After inhalation of the infectious conidia, a mold-to-yeast conversion takes place within the [[Anantomical development of lungs|lungs]]. 
*   **Dissemination**: The yeast form subsequently spreads hematogenously (via the blood) to infect the reticuloendothelial system.

**Clinical Manifestations**
The clinical presentation of penicilliosis is typically divided into two major types of manifestations:
1.  **Systemic Infection**: The clinical picture closely mimics disseminated histoplasmosis. Patients present with:
    *   Fever
    *   Weight loss
    *   Dyspnea
    *   Lymphadenopathy
    *   Hepatosplenomegaly
2.  **Cutaneous Disease**: Patients frequently develop characteristic warty skin lesions that closely mimic [[molluscum contagiosum]].

**Laboratory Diagnosis**
Diagnosis relies heavily on the morphological identification of the fungus from clinical specimens and culture isolation.

*   **Specimens**: Tissue sections, skin scrapings, and blood smear preparations.
*   **Direct Microscopy and Histopathology**: 
    *   Microscopic examination reveals characteristic oval or elliptical yeast cells. 
    *   The hallmark feature is the presence of a central septation (or septum) within the yeast cell, which indicates that the organism divides by transverse fission rather than by budding.

> [!warning] Diagram Alert
> Drawing showing an oval yeast cell of Penicillium marneffei with a distinct central septation, illustrating division by transverse fission, juxtaposed against a budding yeast cell for comparison.

*   **Culture Characteristics**: As a dimorphic fungus, its growth characteristics depend on the incubation temperature:

| Temperature | Morphological Phase | Key Culture Characteristics |
| :--- | :--- | :--- |
| **25°C** | Mold form (Mycelial) | Grows rapidly on Sabouraud Dextrose Agar (SDA), typically producing a characteristic, diffusible red pigment. |
| **37°C** | Yeast form | Converts to the yeast phase, reflecting the form found in human tissues. |

**Mnemonic for *Penicillium marneffei***
**BAMBOO**
*   **B** – Bamboo rats (Primary reservoir)
*   **A** – AIDS defining opportunistic infection
*   **M** – Molluscum contagiosum-like skin lesions
*   **B** – Blood spread to the reticuloendothelial system
*   **O** – Oval yeast cells dividing by transverse fission (central septation)
*   **O** – Orient / South East Asia (Endemic region)

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
