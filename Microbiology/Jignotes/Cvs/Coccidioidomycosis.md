---
status: pending
tags: []
subject: Microbiology
topic: Cvs
up: 505
---

# Coccidioidomycosis

### Etiology and Epidemiology
*   **Causative Agent:** Coccidioidomycosis is caused by Coccidioides immitis, a highly virulent dimorphic fungus.
*   **Common Nomenclature:** Also known clinically as Valley fever (specifically associated with California) or Desert rheumatism. 
*   **Geographic Distribution:** Endemic primarily in the southwestern United States (California, Nevada, Utah, Arizona, New Mexico, Texas), northern Mexico, and parts of South America. 

### Morphology and Life Cycle
Coccidioides immitis exhibits thermal dimorphism, existing in two distinct morphological forms depending on the environment. 

| Environment | Temperature | Morphological Form | Pathological Role |
| :--- | :--- | :--- | :--- |
| **Soil/Culture** | Room Temperature (25°C) | Hyphal filaments | Fragments into highly infectious, airborne arthrospores. |
| **Host Tissue** | Body Temperature (37°C) | Spherules | Large structures filled with multiple endospores. |

> [!warning] Diagram Alert
> Life cycle of Coccidioides immitis showing transition from environmental arthrospores to tissue spherules filled with endospores

### Pathogenesis and Cardiovascular (CVS) Involvement
While primarily a respiratory pathogen, the interaction of Coccidioides immitis with the [[Omega-3 Fatty Acid#Cardiovascular System|cardiovascular system]] is the primary driver of disseminated and severe disease.
*   **Inhalation:** Airborne arthrospores are inhaled and enter the lungs.
*   **Germination:** Once in the lungs, they germinate and develop into large spherules (20 to 40 μm) filled with numerous endospores.
*   **Hematogenous Dissemination (CVS Spread):** The rupture of the spherule releases the endospores directly into the surrounding tissue and bloodstream. The cardiovascular system acts as the transport network, facilitating the hematogenous spread of endospores to distant organs where they form new spherules. 

### Clinical Manifestations
*   **Primary Pulmonary Infection:** Often asymptomatic or presents as a mild, self-limiting atypical pneumonia. 
*   **Disseminated Disease:** Driven by the bloodstream spread. Common sites of secondary infection include:
    *   **Skeletal System:** Destructive lesions in bones.
    *   **Central Nervous System (CNS):** Can cross the blood-brain barrier resulting in severe, often fatal meningitis.

### Laboratory Diagnosis
Due to the highly infectious nature of the arthrospores, extreme caution is required. Routine cultivation carries a significant risk for accidental laboratory-acquired infections. 
*   **Direct Microscopy:** Histological examination of body fluids (such as sputum, pus, or draining fistulas) or tissue biopsies. 
    *   *Diagnostic feature:* Presence of characteristic large spherules containing endospores.
*   **Culture:** Can be grown on standard fungal media (e.g., Sabouraud dextrose agar), but reversion to the highly infectious spore-bearing form occurs. 
*   **Serology/Antigen Testing:** 
    *   Exoantigen test: Detects cell-free antigens produced by young mycelial colonies using an immunodiffusion assay.
*   **Molecular Methods:** [[Molecular Diagnostics|Polymerase chain reaction]] ([[PCR]]) is used for rapid and accurate detection of specific fungal DNA sequences.

**Mnemonic:**
Remember the key features of Coccidioidomycosis with **SAD**:
*   **S**pherules containing endospores (Tissue phase)
*   **A**rthrospores (Infectious environmental phase)
*   **D**esert rheumatism / Dissemination (via the bloodstream)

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
