---
status: pending
tags: []
subject: Microbiology
topic: Mycology
up: 246
---

# Paracoccidioides brasiliensis

### General Characteristics
Paracoccidioides brasiliensis is a thermally dimorphic fungus that acts as the causative agent of [[paracoccidioidomycosis]] (also known as South American blastomycosis). It exists in the environment as a mold and transforms into a pathogenic yeast inside the human host.

*   **Thermal Dimorphism:**
    *   **At 25Â°C (Environment/Culture):** Exists as a mycelial form (mold) with septate hyphae.
    *   **At 37Â°C (Host Tissues/Culture):** Exists as a yeast form.

### Epidemiology and Risk Factors
*   **Geographic Distribution:** Endemic to Central America and South America, with the highest prevalence in Brazil.
*   **Target Population:** Over 90% of symptomatic cases occur in mature adult males. 
*   **Hormonal Influence:** [[Estrogen]] is believed to inhibit the transition of the fungus from the mycelial form to the pathogenic yeast form, explaining the strong male predominance.
*   **Occupational Hazard:** Highly associated with rural and agricultural workers exposed to soil.

### Morphology
The yeast form of Paracoccidioides brasiliensis is highly distinctive and serves as a major diagnostic hallmark.

*   **Size:** 8-15 Âµm in diameter.
*   **Features:** Round, thick-walled yeast cells exhibiting multiple, narrow-necked buds attached circumferentially around the parent cell.
*   **Classic Descriptions:** 
    *   Pilot wheel appearance (resembling a ship's steering wheel).
    *   Mickey Mouse appearance (when fewer buds are present).

> [!warning] Diagram Alert
> drawing of a central thick-walled round yeast cell with multiple smaller narrow-necked buds budding circumferentially, resembling a ship's steering wheel

### Pathogenesis and Clinical Manifestations
Infection is acquired exogenously through the inhalation of infectious conidia from the environment. Person-to-person transmission does not occur.

#### 1. Primary Pulmonary Infection
*   Inhaled spores germinate into yeast cells in the lungs.
*   Often asymptomatic and self-limiting in immunocompetent individuals.

#### 2. Chronic Form (Adult Form)
*   Accounts for 90% of clinical cases.
*   Results from the reactivation of quiescent lung lesions.
*   **Pulmonary manifestations:** Progressive granulomatous disease of the lungs, primarily affecting the lower lobes, leading to pulmonary [[fibrosis]].
*   **Mucocutaneous lesions:** Painful, destructive ulcers commonly develop on the mucosa of the mouth and nose. 
*   **Lymph nodes:** Significant cervical lymphadenopathy.
*   **Skin:** Cutaneous lesions resulting from dissemination.

#### 3. Acute/Subacute Form (Juvenile Form)
*   Rare (<10% of cases) but severe and rapidly progressive.
*   Primarily affects children, adolescents, and severely immunocompromised hosts.
*   Characterized by massive dissemination to the reticuloendothelial system, presenting with [[Chronic Liver Disease|hepatomegaly]], splenomegaly, and diffuse lymphadenopathy. High mortality rate if untreated.

### Laboratory Diagnosis
Accurate diagnosis depends on identifying the unique morphological features of the yeast or isolating the fungus in culture.

| Diagnostic Method | Description/Findings |
| :--- | :--- |
| **Direct Microscopy** | Specimens: Sputum, pus, tissue biopsies, or scrapings.<br>Techniques: [[KOH mount]], Hematoxylin and Eosin stain, Periodic acid-Schiff stain, or Gomori methenamine silver stain.<br>Findings: Round, thick-walled yeasts with multiple circumferential narrow-necked buds (pilot wheel appearance). |
| **Culture at 25Â°C** | Grown on Sabouraud dextrose agar (SDA). Yields the slow-growing mycelial form (mold). |
| **Culture at 37Â°C** | Grown on Brain heart infusion agar (BHI) supplemented with blood and glutamine. Promotes mold-to-yeast conversion. |
| **Immunodiagnosis** | Detection of antibodies using immunodiffusion or [[Enzyme-Linked Immunosorbent Assay\|ELISA]]. Targets the highly specific gp43 antigen of the fungus. |

### Treatment
Prolonged antifungal therapy is required to prevent relapse. The choice of drug depends on the severity of the disease.

1.  **Mild to Moderate Disease:** Oral [[Itraconazole]] is the drug of choice. Alternative azoles like [[Ketoconazole]] or [[Fluconazole]] can also be used.
2.  **Severe or Disseminated Disease:** Intravenous [[Amphotericin B]] (or [[Amphotericin|Liposomal amphotericin B]]) is indicated until the patient stabilizes, followed by oral azole step-down therapy.

### Mnemonic
To remember the key facts about *Paracoccidioides brasiliensis*, think of a male **PILOT** flying to **SOUTH AMERICA**:
*   **P** - Pilot wheel appearance (multiple narrow-based buds)
*   **I** - Itraconazole (treatment of choice)
*   **L** - Lungs and [[lymph nodes]] (primary sites of infection)
*   **O** - Oral / Oronasal mucosal ulcers
*   **T** - Thermally dimorphic fungus
*   **SOUTH AMERICA** - Endemic region (Brazil) and male predominance (pilots).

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
