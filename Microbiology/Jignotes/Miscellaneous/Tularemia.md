---
status: pending
tags: []
subject: Microbiology
topic: Miscellaneous
up: 639
---

# Tularemia

### Etiology and Microbiology
Tularemia is a zoonotic infection primarily caused by the bacterium **[[Francisella tularensis]]** (formerly known as *Pasteurella tularensis*). 

| Feature | Description |
| :--- | :--- |
| **Morphology** | Gram-negative coccobacillus, highly pleomorphic, small size (0.3-0.7 µm x 0.2 µm). |
| **Oxygen Requirement** | Strict aerobe (obligate aerobe). |
| **Motility & Spores** | Non-motile and non-sporing. |
| **Capsule** | Possesses a lipid-rich capsule (polysaccharide in nature) which is non-toxic but acts as a major virulence factor by protecting against phagocytic destruction. |
| **Intracellular Status** | Facultative intracellular parasite; survives and multiplies within host macrophages and other cells. |

> [!warning] Diagram Alert
> Microscopic morphology showing small, pleomorphic gram-negative coccobacilli with lipid-rich capsules

### Epidemiology and Transmission
Tularemia is highly infectious and is known by alternative names such as **Rabbit fever** and **Deerfly fever**. Due to its high infectivity via aerosolization, *Francisella tularensis* is classified as a **Category A agent of bioterrorism**. 

*   **Reservoirs:** Wild and domestic mammals (especially rodents, rabbits, and lemmings), birds, and house pets. 
*   **Vectors:** Biting or blood-sucking arthropods, prominently [[ticks]], deerflies, and tabanid flies.
*   **Modes of Transmission:**
    1.  **Arthropod Bites:** Tick or deerfly bites.
    2.  **Direct Contact:** Handling contaminated animal tissues or carcasses (common in hunters, trappers, butchers, and veterinarians).
    3.  **Ingestion:** Consuming undercooked infected meat or drinking contaminated water.
    4.  **Inhalation:** Inhaling infective aerosols (a major hazard for laboratory workers and in bioterrorism events). 
*   *Note:* There is **no person-to-person transmission**.

> **Mnemonic:** Risk factors and transmission of Tularemia can be remembered with **RABBIT**:
> **R**odents and Rabbits (main reservoirs)
> **A**erosol inhalation (bioterrorism, lab workers)
> **B**ug bites (ticks, deerflies)
> **B**utchers and hunters (occupational hazard)
> **I**ntracellular parasite
> **T**issue contact (handling infected animal carcasses)

### Clinical Syndromes
The incubation period generally ranges from 2 to 10 days. The onset is typically abrupt with flu-like symptoms (chills, fever, headache, malaise, anorexia, myalgia, and fatigue). Based on the portal of entry, it manifests in several distinct clinical syndromes:

1. **Ulceroglandular tularemia** 
   * The most common form (75–85% of cases).
   * Characterized by a painful, punched-out ulcerative lesion at the site of inoculation (e.g., on hands/forearms from handling animals, or on the trunk/lower extremities from insect bites).
   * Accompanied by severe regional lymphadenopathy.
   > [!warning] Diagram Alert
> Illustration of a patient's hand with a characteristic punched-out skin ulcer and swollen axillary lymph nodes

2. **Glandular tularemia**
   * Similar to the ulceroglandular form with pronounced regional lymphadenopathy, but lacking a visible primary skin ulcer.

3. **Oculoglandular tularemia**
   * Results from direct contamination of the eye (e.g., rubbing eyes with contaminated fingers).
   * Presents as purulent [[conjunctivitis]] associated with preauricular lymphadenopathy.

4. **Oropharyngeal tularemia**
   * Contracted via ingestion of contaminated undercooked meat or water.
   * Presents with membranous pharyngitis mimicking diphtheria, alongside cervical lymphadenopathy. (Often associated with "Lemming fever" in Norway).

5. **Pulmonary tularemia**
   * Caused by aerosol inhalation or hematogenous spread from another site.
   * Presents as [[atypical pneumonia]] with patchy infiltrates, non-productive cough, and chest pain. Highly fatal if untreated.

6. **Typhoidal tularemia**
   * A systemic, septicemic illness lacking localized signs (no obvious ulcer or lymphadenopathy).
   * Resembles [[typhoid fever]] with gastrointestinal symptoms, profound systemic toxicity, and high mortality.

### Laboratory Diagnosis
Due to extreme infectivity, clinical samples must be handled cautiously using **Biosafety Level 3 (BSL-3)** precautions to prevent laboratory-acquired infections. 

*   **Direct Microscopy:** [[Staining techniques - Gram staining#Gram Staining|Gram staining]] is rarely helpful as the organisms are poorly stained and sparse. Direct immunofluorescence (DIF) using fluorescently labeled monoclonal antibodies can detect the antigen in clinical specimens (ulcer scrapings, lymph node biopsies, sputum).
*   **Culture:** 
    * *Francisella tularensis* is extremely fastidious and requires a sulfhydryl source like **cysteine** for growth.
    * Specialized media include **BCG agar** (blood cysteine glucose agar), **CHAB agar** (cysteine heart agar supplemented with 9% heated sheep blood), or **Buffered charcoal yeast extract agar** (BCYE).
    * Incubated aerobically at 37°C for 2–4 days. Produces blue-gray, smooth, slightly mucoid colonies with a small zone of alpha-hemolysis.
*   **Serology:** 
    * Agglutination tests are frequently used. A titer of 1:80 or higher is considered diagnostic.
    * *Caution:* False-positive reactions can occur due to cross-reactivity with the somatic antigens of *[[Brucella]]* species.

### Treatment and Prevention

| Modality | Recommendations / Drugs |
| :--- | :--- |
| **First-Line Antibiotics** | **[[Streptomycin]]** or **[[Gentamicin]]** are the drugs of choice for severe infections. |
| **Alternative Antibiotics** | **[[Doxycycline]]** (a tetracycline) or **[[Ciprofloxacin]]** (a fluoroquinolone) can be used for milder cases or as alternatives. |
| **Prevention** | An attenuated vaccine (live-attenuated) is available for high-risk personnel (e.g., laboratory workers, veterinarians). |
| **General Measures** | Vector control (tick/fly repellents), protective clothing, and utilizing gloves/masks when skinning or handling wild animal carcasses. |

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
