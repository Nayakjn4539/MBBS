---
status: pending
tags: []
subject: Pathology
topic: Lung
up: 540
---


# Histoplasmosis of the Lung

## Introduction and Etiology
*   **Causative Organism**: Histoplasmosis is caused by the oval organism [[Histoplasma capsulatum]], which is a medically important dimorphic fungus.
*   **Mode of Transmission**: Infection is acquired primarily through the inhalation of infected dust or bird droppings.
*   **Target Population**: While it can affect healthy individuals, it acts as a severe opportunistic infection in immunocompromised hosts, specifically in patients suffering from [[HIV  AIDS|HIV/AIDS]].

## Pathogenesis and Clinical Presentation
*   Following the inhalation of spores, the organisms reach the lung parenchyma where they are typically engulfed by [[macrophages]].
*   **Clinical Course**:
    *   The condition may remain entirely asymptomatic in many individuals.
    *   In symptomatic cases, it produces localized pulmonary lesions.
    *   In severely immunocompromised states, the infection can disseminate via the bloodstream to multiple organs, heavily infiltrating the reticuloendothelial system (including the liver, spleen, and bone marrow).

## Morphologic and Pathologic Features
### Gross Features
*   The pulmonary lesions closely mimic those seen in primary [[tuberculosis]].
*   The infection produces a primary lesion identical to a Ghon's complex, which is characterized by a focal parenchymal lung lesion coupled with the involvement of the draining regional lymph nodes.

### Microscopic Features
*   **Granulomatous Inflammation**: The characteristic tissue response is a granulomatous reaction.
*   **Type of Necrosis**: The lung tissue develops a caseating granuloma, which imparts a distinct cheese-like appearance. This represents a combination of coagulative necrosis and liquefactive necrosis.

> [!warning] Diagram Alert
> diagram showing a caseating granuloma in the lung with an area of central necrosis, surrounded by epithelioid macrophages, lymphocytes, and multinucleated giant cells containing Histoplasma yeast forms

## Laboratory Diagnosis
The diagnosis hinges on the visualization of the organism or its isolation from clinical specimens.

### Sputum Examination
*   A freshly collected sputum sample is smeared and stained.
*   A Giemsa smear is highly effective for identifying the organisms within the sputum.
*   General fungal stains, such as the Periodic acid-Schiff stain (PAS) and Gomori methenamine silver (GMS), can also be utilized to highlight the fungal cell walls in tissue and cytology specimens.

### Bone Marrow Examination
*   In patients with suspected disseminated infection, a bone marrow aspiration and bone marrow trephine biopsy are strongly indicated.
*   Microscopic examination of the bone marrow smears reveals the oval [[Histoplasmosis|Histoplasma]] organisms residing intracellularly within the macrophages.

### Diagnostic Modalities Summary
| Diagnostic Specimen / Procedure | Key Findings / Stains Utilized |
| :--- | :--- |
| **Sputum Examination** | Organisms can be identified using a Giemsa smear. |
| **Lung Biopsy** | Presence of a caseating granuloma; organisms are highlighted by GMS stain and PAS stain. |
| **Bone Marrow Aspirate** | Demonstration of intracellular oval organisms within macrophages. |

## Mnemonic
**"Histo Hides in macrophages, from inhaled bird Habitats."**
*   **Histo**: Histoplasmosis
*   **Hides in macrophages**: The organism is typically found intracellularly within macrophages (readily seen in the bone marrow).
*   **Habitats (Bird)**: The infection is contracted via the inhalation of infected dust or bird droppings.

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
