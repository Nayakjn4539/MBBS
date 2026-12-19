---
status: pending
tags: []
subject: Microbiology
topic: Cvs
up: 506
---

# Paracoccidioidomycosis

### Paracoccidioidomycosis (South American Blastomycosis)

**Overview**
*   **Causative Agent:** [[Paracoccidioides brasiliensis]]
*   **Fungal Classification:** Dimorphic fungus (exists as a mold in the environment at ambient temperatures and as a [[yeast]] in human tissues at body temperature).
*   **Geographical Distribution:** Endemic spread is strictly restricted to Central America and South America (most notably Brazil).

**Epidemiology & Risk Factors**
*   **Demographics:** Over 90% of symptomatic cases occur in mature adult males.
*   **Hormonal Protection:** Female [[estrogen]] is thought to actively inhibit the phase transition of the organism from its environmental mycelial form to the infectious yeast form, offering natural resistance to females.
*   **Occupational Risk:** Predominantly seen in agricultural workers exposed to soil and dust.

**Pathogenesis & Systemic Spread**
*   **Route of Entry:** Infection is acquired via the inhalation of airborne [[spores]] from the environment.
*   **Primary Infection:** Leads to a primary pulmonary infection in the lungs, which frequently remains asymptomatic or resolves spontaneously in healthy individuals. 
*   **Dissemination:** The pathogen can enter the bloodstream and lymphatic system, disseminating to secondary sites. It has a strong tropism for the mucous membranes, skin, and the reticuloendothelial system.

**Clinical Manifestations**
Paracoccidioidomycosis presents primarily in two distinct clinical syndromes:

| Feature | Acute/Subacute Form (Juvenile Form) | Chronic Form (Adult Form) |
| :--- | :--- | :--- |
| **Frequency** | Rare (<10% of cases) | Most common (~90% of cases) |
| **Patient Profile** | Children, adolescents, and young adults | Older adult men |
| **Pathogenesis** | Rapid and aggressive progression | Results from the reactivation of quiescent lung lesions |
| **Major Symptoms** | Heavy involvement of the reticuloendothelial system (liver, spleen, lymph nodes) and multiple viscera | Progressive pulmonary disease characterized by severe pulmonary fibrosis |
| **Distinctive Signs** | Diffuse lymphadenopathy, massive [[Chronic Liver Disease\|hepatosplenomegaly]], and bone marrow dysfunction | Painful, destructive mucocutaneous lesions (especially around the mouth and nose), and cervical lymphadenopathy |

**Laboratory Diagnosis**
*   **Specimen Collection:** Sputum, pus aspirate, tissue biopsies, or scrapings from skin lesions and mucosal lesions.
*   **Direct Microscopy & Histopathology:**
    *   Stains used: Hematoxylin and Eosin stain (H&E), Periodic acid-Schiff stain (PAS), or Gomori methenamine silver stain (GMS).
    *   Microscopy reveals large, round, thick-walled yeast cells (15-30 µm) featuring multiple narrow-necked buds attached circumferentially around the parent cell.
    *   **Pathognomonic Appearance:** Described as a **"pilot wheel"**, **"ship's steering wheel"**, or **"Mickey Mouse"** appearance.
*   **Culture:**
    *   Grown on Sabouraud dextrose agar (SDA) at 25°C: Yields the mycelial phase (mold).
    *   Grown on Brain Heart Infusion agar (BHI) supplemented with blood and glutamine at 37°C: Converts to the diagnostic yeast phase.
*   **Serology:**
    *   Tests like Immunodiffusion or [[Enzyme-Linked Immunosorbent Assay]] (ELISA) are used to detect patient antibodies.
    *   Targets the highly specific gp43 antigen of *Paracoccidioides brasiliensis*.

> [!warning] Diagram Alert
> Microscopic drawing or histological slide of Paracoccidioides brasiliensis showing a central thick-walled yeast cell surrounded by multiple narrow-necked buds, resembling a ship's steering wheel

**Treatment and Management**
*   **Mild to Moderate Disease:** Oral [[Itraconazole]] is the drug of choice for prolonged therapy.
*   **Severe or Disseminated Disease:** Intravenous [[Amphotericin B]] is required initially, followed by step-down suppressive therapy with oral [[azoles]].

**Mnemonic**
To remember the key facts about Paracoccidioidomycosis:
**"The South American Captain"**
*   **South American:** Endemic to South/Central America.
*   **Captain:** Mostly affects **Males** (Captains).
*   **Ship's Wheel:** Morphology shows a classic **Pilot wheel** appearance.
*   **Mouth:** Captains get scurvy; this fungus causes severe **mouth/mucosal lesions**.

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
