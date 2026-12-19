---
status: pending
tags: []
subject: Microbiology
topic: Mycology
up: 244
---

# Histoplasma Capsulatum

### General Overview
Histoplasma capsulatum is a thermally dimorphic fungus responsible for causing [[histoplasmosis]] (also known as Darling's disease or Ohio valley fever), which is a severe systemic mycosis. It is unique because it is the only fungus that exhibits true intracellular parasitism within the reticuloendothelial system.

### Classification and Varieties
There are three recognized varieties of this fungus:
1. **H. capsulatum var. capsulatum**: Causes classical histoplasmosis (most common in humans).
2. **H. capsulatum var. duboisii**: Causes African histoplasmosis (characterized by skin and bone involvement with larger yeast cells).
3. **H. capsulatum var. farciminosum**: Causes epizootic histoplasmosis (primarily affects animals).

### Epidemiology and Habitat
* **Endemic Regions**: It is found worldwide but is highly endemic in the United States, particularly within the Ohio and Mississippi River Valleys. In India, it is frequently reported in West Bengal along the Ganga River.
* **Natural Habitat**: The fungus thrives in humid, acidic soil enriched with bird droppings, chicken droppings, or bat guano.
* **Transmission**: Infection is acquired by the inhalation of airborne conidia (spores) when contaminated soil is disturbed (e.g., during construction or cave exploration). It is *not* communicable from person to person.

### Morphology
As a dimorphic fungus, it exists in two distinct morphological phases depending on the temperature:

| Temperature | Phase | Microscopic Features |
| :--- | :--- | :--- |
| **25°C (Environment/Culture)** | Mycelial form (Mold) | Produces white to buff-brown colonies. Characterized by thick-walled, spherical tuberculate macroconidia with prominent finger-like projections, alongside smaller microconidia. |
| **37°C (Host Tissue/Culture)** | Yeast form | Tiny, oval yeast cells (2–4 µm) displaying narrow-based budding. Exists obligately inside [[macrophages]]. (*Note: var. duboisii has much larger yeast cells measuring 7-15 µm*). |

> [!warning] Diagram Alert
> Illustration showing the dimorphic phases of Histoplasma capsulatum: environmental mold phase with distinctive tuberculate macroconidia at 25°C, and the tissue yeast phase with tiny narrow-based budding yeast cells clustered inside a macrophage at 37°C

### Pathogenesis
1. Airborne [[spores]] are inhaled into the lungs.
2. In the alveoli, they germinate into yeast-like cells.
3. The yeast cells are engulfed by host macrophages.
4. Instead of being destroyed, they actively multiply intracellularly and disseminate widely through the reticuloendothelial system (specifically the liver, [[spleen]], [[lymph nodes]], and bone marrow).

### Clinical Manifestations
Clinical presentation varies based on host immunity and inoculum size:
* **Acute Pulmonary Histoplasmosis**: Most common presentation. Often a mild, self-limiting flu-like illness. Chest X-rays may show pulmonary infiltrates with hilar or mediastinal lymphadenopathy.
* **Chronic Cavitary Histoplasmosis**: Typically occurs in older adults or smokers with underlying structural lung disease (e.g., [[emphysema]]). Clinically resembles [[tuberculosis]].
* **Mucocutaneous Histoplasmosis**: Development of painful, destructive ulcers on the skin and oral mucosa (especially common in Indian patients).
* **Disseminated Histoplasmosis**: Occurs in immunocompromised patients (e.g., [[AIDS]], organ transplant recipients) or the extremes of age. Characterized by fever, weight loss, [[Chronic Liver Disease|hepatosplenomegaly]], and lymphadenopathy. It involves multiple viscera and can be rapidly fatal if left untreated.

### Laboratory Diagnosis
* **Specimen Collection**: Sputum, bone marrow aspirate, lymph node aspirate, blood, or tissue biopsies.
* **Direct Microscopy**: 
  * Periodic acid-Schiff (PAS) stain, Giemsa stain, or Gomori methenamine silver (GMS) stain of tissue biopsies.
  * Reveals characteristic tiny, oval yeast cells (2-4 µm) with narrow-based budding residing *within* macrophages against an underlying granulomatous response.
* **Culture (Gold Standard)**: 
  * Inoculated onto Sabouraud dextrose agar (SDA) and Brain Heart Infusion (BHI) agar at both 25°C and 37°C.
  * Growth is slow (often taking 4-6 weeks). Identification relies on observing the pathognomonic tuberculate macroconidia in the 25°C mold phase.
* **Immunodiagnosis**: 
  * **[[Streptococcus pyogenes#Antigen Detection|Antigen Detection]]**: Detection of Histoplasma exoantigen in urine or serum via [[Enzyme-Linked Immunosorbent Assay|ELISA]]. Highly sensitive and useful for rapid diagnosis in acute or disseminated disease.
  * **Antibody Detection**: Complement fixation or immunodiffusion.
* **Skin Test**: Injection of histoplasmin antigen to demonstrate delayed-type hypersensitivity. Mainly used for epidemiological studies, as it indicates prior exposure rather than active infection.

### Treatment
| Clinical State | Drug of Choice |
| :--- | :--- |
| **Mild to Moderate/Chronic Cavitary Disease** | Oral [[Itraconazole]] |
| **Severe Acute Pulmonary or Disseminated Disease** | Intravenous [[Amphotericin\|Liposomal amphotericin B]] |

*Note: For patients with AIDS, lifelong suppressive therapy with Itraconazole may be required to prevent relapse.*

### Mnemonic
**HISTO** 
**H** - **H**abitat includes bat/bird droppings
**I** - **I**ntracellular (hides inside macrophages)
**S** - **S**pelunker’s risk (cave explorers)
**T** - **T**uberculate macroconidia (classic lab finding)
**O** - **O**hio and Mississippi River Valleys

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
