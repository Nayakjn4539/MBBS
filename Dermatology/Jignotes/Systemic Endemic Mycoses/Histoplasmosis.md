---
status: pending
tags: []
subject: Dermatology
topic: Systemic Endemic Mycoses
up: 139
---

# Histoplasmosis

### Etiology and Epidemiology
*   **Causative Agent:** Caused by *[[Histoplasma capsulatum]]*, which is a dimorphic fungus.
*   **Source:** It exists in nature as a soil saprophyte and is frequently found in bat feces and bird feces. Infection primarily occurs via inhalation of aerosolized fungus, leading to a primary pulmonary focus.
*   **Geographic Distribution:** 
    *   Highly endemic in North America, particularly in the central United States along the Mississippi River basin and Ohio river valleys.
    *   Also found along the Potomac, Delaware, Hudson, and St. Lawrence rivers.
    *   Globally found in river valleys in both tropical and temperate zones (with the notable exception of the Nile River Valley). 
    *   Heavily endemic in Puerto Rico and Nicaragua, with reports from South America, Central Africa, China, and Southeast Asia.

### Pathogenesis and Histopathology
*   **Microscopic Appearance (Tissue):** The organism appears as 2–3 µm round bodies located evenly throughout the cytoplasm of large [[macrophages]]. Each organism is surrounded by a characteristic pseudocapsule. 
*   **Variant:** In African histoplasmosis, the organisms are significantly larger (10–13 µm in diameter) and are classically found within multinucleated giant cells.
*   **Morphological Variations:** While typically appearing as intracellular round bodies, mycelial and pleomorphic budding forms (resembling *Candida*) are sometimes seen in cavitary pulmonary disease, endocardial disease, aortic plaques, or skin lesions.
*   **Culture Characteristics:** 
    *   Grown on Sabouraud dextrose agar, Mycosel medium, or brain-heart infusion agar (with added blood). 
    *   Produces a white, fluffy colony featuring microconidia and echinulate macroconidia. 
    *   Requires incubation at both room temperature (to demonstrate the mycelial phase) and at 37°C.

> [!warning] Diagram Alert
> Illustration comparing the intracellular appearance of Histoplasma capsulatum (evenly distributed within the macrophage) versus Leishmania (lined up at the periphery of the macrophage)

### Clinical Features
The clinical presentation varies based on the host's immune status and the extent of dissemination.

**1. Primary Pulmonary Histoplasmosis**
*   Typically presents as a benign, self-limited acute pneumonitis associated with fever and lymphadenopathy.
*   Resolves rapidly, often leaving behind lung calcifications and a positive histoplasmin skin test as the only residua. 
*   Approximately 4% of patients may present with [[erythema nodosum]].
*   *Note:* Severe pneumonitis can occur following massive exposure, such as in cave workers or travelers returning from endemic areas.

**2. Chronic Pulmonary Histoplasmosis**
*   A chronic pulmonary form is recognized, primarily occurring in patients with underlying emphysema.

**3. Disseminated Histoplasmosis**
Hematogenous spread can involve the reticuloendothelial system, genitourinary tract, adrenal glands, gastrointestinal tract, and heart. 
*   **Mucocutaneous Lesions:** Found in roughly 20% of disseminated cases. The oronasopharynx is the most common site, presenting with solid, indurated plaques that eventually ulcerate to become deep-seated, painful, and secondarily infected. Perianal lesions may also occur.
*   **Cutaneous Lesions:** Present in ~6% of all disseminated cases, but the incidence rises to 10–25% in AIDS patients and renal transplant recipients. The morphology is non-specific and protean, including umbilicated nodules, papules, plaques, ulcers, cellulitis, [[abscesses]], pyoderma, and pustules.
*   **Pediatric Dissemination:** In children, the most common skin manifestation is [[Hemorrhagic Disorders|purpura]]. This usually appears just a few days before death and correlates with severe reticuloendothelial involvement, emaciation, chronic fever, and significant GI symptoms.

### Poor Prognostic Factors in HIV-Positive Patients
In the HIV-positive population, the following factors are independently associated with death during the first 30 days of antifungal treatment:
*   Dyspnea
*   Platelet count < 100,000/mm³
*   Lactate dehydrogenase (LDH) level greater than twice the upper limit of normal

### Diagnosis
*   **Direct Examination:** Organisms can be demonstrated in peripheral blood, sputum, bronchial washings, [[cerebrospinal fluid]], sternal marrow, lymph node touch smears, or ulcer biopsies. 
*   **Stains:** Organisms are best visualized using Giemsa stain, periodic acid-Schiff (PAS), or Grocott's methenamine silver (GMS).
*   **Culture & Molecular Testing:** Blood, urine, and tissue should be cultured. Rapid identification is facilitated by PCR primers and a DNA hybridization probe test targeting organism-specific ribosomal RNA. 

| Diagnostic Differentials (Intracellular Parasites) | Key Distinguishing Features |
| :--- | :--- |
| **Histoplasma capsulatum** | 2-3 µm bodies, distributed evenly throughout the macrophage cytoplasm, lacks a kinetoplast. |
| **Leishmania species** | Contains a kinetoplast, organisms tend to line up at the periphery of the macrophage cell/vacuole. |

*Mnemonic for Histoplasmosis:*
**H-I-S-T-O**
**H**istoplasma capsulatum (dimorphic fungus)
**I**nhalation of spores
**S**oil saprophyte (associated with bat/bird feces)
**T**emperate river valleys (Mississippi, Ohio)
**O**ronasopharyngeal ulcers in disseminated disease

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
