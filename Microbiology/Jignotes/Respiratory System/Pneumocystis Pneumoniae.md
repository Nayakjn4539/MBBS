---
status: pending
tags: []
subject: Microbiology
topic: Respiratory System
up: 552
---

# Pneumocystis Pneumoniae

### Pneumocystis Pneumonia (PcP)

**Pneumocystis pneumonia (PcP)** is a severe, opportunistic [[atypical pneumonia]] caused by the organism [[HIV  AIDS|Pneumocystis jirovecii]]. It is a major cause of morbidity and mortality in immunocompromised patients, particularly those with [[AIDS]].

#### Taxonomy and Microbiology
*   **Causative Agent:** Pneumocystis jirovecii (formerly known as Pneumocystis carinii). The term *P. carinii* is now reserved specifically for the species that infects rats. 
*   **Classification:** Originally thought to be a protozoan due to its morphological forms (cysts and trophozoites), it is now classified as a fungus (related to ascomycetous yeasts) based on nucleic acid sequencing.
*   **Unique Feature:** Unlike most fungi, the [[cell membrane]] of *P. jirovecii* lacks [[Antimicrobial action - Anti Microbial Agents that act on cell membrane|ergosterol]].

#### Morphology
*P. jirovecii* exists in two primary morphological forms in human tissues:
1.  **Cysts:** The infective environmental form. 
2.  **Trophozoites:** The active, multiplying form found inside the human host (contains 4–8 sporozoites).

#### Epidemiology and Transmission
*   **Prevalence:** The organism is ubiquitous in nature. Almost 100% of children worldwide possess anti-pneumocystis antibodies, indicating early and widespread asymptomatic exposure.
*   **Transmission:** Occurs via the **inhalation** of airborne cysts from the environment. It is generally *not* transmitted from person to person.
*   **Reactivation:** In immunocompromised patients, the disease is thought to develop primarily from the activation of pre-existing, dormant organisms residing in the lungs rather than a newly acquired infection. 

#### Pathogenesis
*   Inhaled cysts reach the alveoli of the lungs and transform into the trophozoite stage.
*   The multiplying trophozoites induce a strong host inflammatory response.
*   This leads to the massive recruitment of plasma cells and the production of a thick, **frothy exudate** that fills the alveolar spaces and severely blocks gas exchange. Due to this specific cellular infiltrate, the condition is historically referred to as **plasma cell pneumonia**.

#### Clinical Manifestations
PcP presents as a classic atypical pneumonia (interstitial pneumonia).
*   **Symptoms:** Insidious onset of fever, progressive dyspnea (shortness of breath), and a dry, non-productive cough. 
*   **Radiographic Findings:** Chest X-rays typically reveal bilateral, diffuse interstitial infiltrates or patchy, diffuse bronchopneumonia. 

#### Laboratory Diagnosis
Because the organism **cannot be cultivated in vitro**, diagnosis relies heavily on direct microscopic visualization and molecular markers.
*   **Specimen Collection:** Bronchoalveolar lavage (BAL) fluid is the ideal and preferred specimen. Induced sputum or open lung biopsy can also be used. (Routine sputum is often inadequate).
*   **Microscopy (The Gold Standard):** 
    *   **Gomori's methenamine silver stain (GMS stain):** Method of choice. It uniquely stains the cysts black against a green background. The cysts characteristically resemble **crushed ping-pong balls**.
    *   *Other stains:* Calcofluor white or simple KOH wet mount can also be utilized. 
*   **Fungal Biomarkers:** Detection of elevated serum **Beta-D-Glucan** (a fungal cell wall component).
*   **Molecular Methods:** [[Molecular Diagnostics|Polymerase chain reaction]] (PCR) assays targeting *P. jirovecii* specific genes are highly sensitive. 

> [!warning] Diagram Alert
> Microscopic view of Gomori's methenamine silver stain showing crushed ping-pong ball shaped cysts of Pneumocystis jirovecii in a lung tissue sample

#### Treatment and Prophylaxis
*   **Drug of Choice:** **[[Cotrimoxazole]]** (a combination of trimethoprim-sulfamethoxazole). 
    *   *Duration:* Administered for 14 days in non-HIV patients and 21 days in HIV/AIDS patients.
*   **Prophylaxis:** Cotrimoxazole is also used for both primary and secondary prophylaxis in AIDS patients (typically initiated when the CD4+ T-cell count falls below 200 cells/μL).
*   **Ineffective Drugs:** Standard antifungal drugs that target fungal cell membranes (e.g., [[amphotericin B]], azoles) are completely **useless** because *P. jirovecii* lacks ergosterol.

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
