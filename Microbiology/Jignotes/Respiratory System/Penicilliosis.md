---
status: pending
tags: []
subject: Microbiology
topic: Respiratory System
up: 570
---

# Penicilliosis

### Penicilliosis (Talaromycosis)

**Overview and Epidemiology**
*   **Causative Agent:** [[Penicillium marneffei]] (recently reclassified as Talaromyces marneffei).
*   **Fungal Classification:** It is a Thermally dimorphic fungus (exists as a mold at 25°C and as a yeast at 37°C).
*   **Endemic Regions:** Highly endemic in Southeast Asian countries including Thailand, Vietnam, and the northeastern state of India (Manipur).
*   **Risk Factors:** Primarily causes an Opportunistic infection in HIV-infected patients (considered an AIDS-defining illness in endemic zones).

**Clinical Manifestations**
The clinical presentation of Penicilliosis is severe and often mimics Disseminated histoplasmosis. 
*   **Systemic and Respiratory Features:**
    *   High-grade fever, severe weight loss, and intense fatigue.
    *   [[Common Respiratory symptoms#Dyspnea|Dyspnea]] (shortness of breath) and non-productive cough, reflecting interstitial pulmonary involvement.
    *   Generalized Lymphadenopathy.
    *   Hepatosplenomegaly (enlargement of the liver and spleen).
*   **Cutaneous Lesions:**
    *   Characteristic warty or papular skin lesions mimicking [[Molluscum contagiosum]].
    *   Lesions frequently have central umbilication and appear on the face, trunk, and extremities.
*   **Other Manifestations:** Can lead to invasive disease such as Endophthalmitis and [[Infective Endocarditis|Endocarditis]].

> [!warning] Diagram Alert
> visual flowchart of the pathogenesis of penicillium marneffei from inhalation of spores to systemic dissemination and characteristic umbilicated skin lesions

**Laboratory Diagnosis**
A combination of microscopy and fungal culture is essential for the definitive diagnosis of Penicilliosis.

*   **Specimens:** Sputum, Bronchoalveolar lavage, Lymph node aspirate, Bone marrow aspirate, blood, or skin biopsy.
*   **Direct Microscopy:**
    *   Staining of tissue sections, skin scrapings, or blood smears using standard histopathological stains.
    *   Reveals characteristic **oval or elliptical yeast cells** located intracellularly within [[Macrophages]].
    *   **Key Diagnostic Feature:** Presence of a clear **Central septation** within the yeast cells.
    *   Unlike other yeasts that divide by budding, Penicillium marneffei divides by **Transverse fission**.
*   **Culture:**
    *   Grown on Sabouraud Dextrose Agar (SDA) at 25°C.
    *   Produces a characteristic **red diffusible pigment** on the agar.
    *   **Microscopic mold morphology:** Lactophenol Cotton Blue (LPCB) mount shows a classic **bottle brush appearance** with septate hyphae, Conidiophores, and Phialides (sterigmata) bearing chains of conidia.

| Diagnostic Method | Key Findings |
| :--- | :--- |
| **Microscopy (In vivo at 37°C)** | Oval yeast cells with Central septation (divides by Transverse fission) |
| **Culture (In vitro at 25°C)** | Mold growth on Sabouraud Dextrose Agar with characteristic **red pigment** |
| **LPCB Mount (Mold Phase)** | Septate hyphae with a **brush-like appearance** |

> [!warning] Diagram Alert
> drawing showing the difference between budding yeast cells and transverse fission with central septation characteristic of Talaromyces marneffei yeast phase

**Treatment**
The management strategy depends on the severity of the infection and the patient's immune status.

*   **Severe / Invasive Penicilliosis:**
    *   Initial induction therapy with intravenous [[Amphotericin B]] (or [[Amphotericin|Liposomal Amphotericin B]]) until clinical improvement is observed.
    *   Followed by maintenance therapy with oral [[Itraconazole]] for 12 weeks.
*   **Mild Penicilliosis:**
    *   Oral Itraconazole as monotherapy for 12 weeks.
*   **Secondary Prophylaxis:** In HIV-infected patients, maintenance therapy may be required until immune reconstitution is achieved via antiretroviral therapy.

**Mnemonic for Penicilliosis / Talaromycosis**
**"RED BRUSH"**
*   **R**ed pigment on SDA culture
*   **E**ndemic in SE Asia / Manipur
*   **D**imorphic fungus
*   **B**rush-like appearance of mold under microscope
*   **R**espiratory and systemic symptoms (mimics Histoplasmosis)
*   **U**mbilicated skin lesions (mimic Molluscum contagiosum)
*   **S**eptation (Central septation / transverse fission in yeast phase)
*   **H**IV opportunistic pathogen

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
