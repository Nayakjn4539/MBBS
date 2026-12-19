---
status: pending
tags: []
subject: Microbiology
topic: Mycology
up: 249
---

# Cryptococcus Gattii

### Taxonomy and Classification
*   Belongs to the genus Cryptococcus, which are encapsulated, yeast-like fungi.
*   The genus consists of two major medically important species: [[Cryptococcus neoformans]] and Cryptococcus gattii.
*   *C. gattii* is antigenically diverse and corresponds specifically to serotype B and serotype C.

### Epidemiology and Habitat
*   **Habitat:** Primarily inhabits the eucalyptus tree (unlike *C. neoformans*, which is characteristically found in soils contaminated with avian excreta and pigeon droppings).
*   **Geographical Distribution:** Historically confined to the tropics.
*   **Notable Outbreaks:** It was responsible for a significant outbreak in Vancouver in 1999, highlighting its ability to cause disease outside traditional tropical zones.

### Comparison: *C. gattii* vs *C. neoformans*
| Feature | Cryptococcus gattii | Cryptococcus neoformans |
| :--- | :--- | :--- |
| **Serotypes** | B and C | A and D |
| **Environmental Niche** | Eucalyptus trees | Soils with pigeon droppings / avian excreta |
| **Geographic Spread** | Tropics, Vancouver | Worldwide (Serotype A); Europe (Serotype D) |
| **Host Preference** | More commonly affects immunocompetent hosts | Primarily an opportunistic pathogen in immunocompromised hosts (e.g., AIDS) |

### Morphology
*   Exists as round, budding yeast cells surrounded by a thick, clear, refractive polysaccharide capsule.
*   They are Gram-positive organisms, but the extensive capsule remains unstained, creating a distinct halo effect around the budding yeast.

> [!warning] Diagram Alert
> Microscopic view comparing the morphology of Cryptococcus yeast cells showing narrow-based budding and a surrounding clear, thick polysaccharide capsule

### Pathogenesis and Virulence Factors
*   **Transmission:** Inhalation of airborne fungal spores or desiccated yeast cells from the environment into the [[Anantomical development of lungs|lungs]].
*   **CNS Spread:** Possesses a unique ability to cross the Blood-Brain Barrier. Yeast cells can migrate directly across the [[Mechanisms maintining Fluidity of Blood\|endothelium]] or be carried inside [[macrophages]] utilizing a "Trojan horse" mechanism.
*   **Major Virulence Factors**:
    1.  **Polysaccharide capsule:** The principal virulence factor; provides robust anti-phagocytic properties and heavily inhibits local host immune responses.
    2.  **[[Melanin]] production:** Facilitated by the enzyme phenyl oxidase, which protects the fungus against oxidative stress inside macrophages.
    3.  **Other enzymes:** Elaborates phospholipase and urease to favor tissue invasion and intracellular survival.

*Mnemonic for Cryptococcus Virulence Factors:* **C**ryptococcus **P**roduces **M**any **U**seful **P**roteins
*   **C**apsule (Polysaccharide)
*   **P**hospholipase
*   **M**elanin
*   **U**rease
*   **P**henyl oxidase

### Clinical Manifestations
*   **Pulmonary Cryptococcosis:** Clinical presentation ranges from asymptomatic colonization to mild, subclinical lung infections, or severe [[pneumonia]].
*   **Cryptococcal Meningitis:** The most severe and classic manifestation, occurring when the fungus disseminates to the brain and meninges. It is characterized by fever, headache, malaise, lethargy, and can have rapid fatal consequences if left untreated.

### Laboratory Diagnosis
1. **Specimen Collection:**
   *   [[Cerebrospinal fluid]] (CSF), [[blood]], or skin scrapings depending on the site of involvement.
2. **Microscopy:**
   *   **Negative Staining:** The India ink stain or Nigrosin stain is highly characteristic, demonstrating a clear refractile capsule displacing the ink particles against a dark background.
   *   **Histopathology:** The Alcian blue stain or Mucicarmine stain can specifically be used to demonstrate the capsule in tissue biopsies.
3. **Culture:**
   *   **Sabouraud's dextrose agar (SDA):** Yields creamy white mucoid colonies (due to the presence of the thick capsule) at 37°C.
   *   **Niger seed agar / Bird seed agar:** Serves as a differential medium; selectively grows *Cryptococcus* as brown colonies due to melanin production mediated by phenyl oxidase.
4. **Antigen Detection:**
   *   **Latex agglutination test:** A rapid, highly sensitive (95%), and specific test designed to detect free capsular antigens directly in CSF or serum.

### Treatment
The treatment protocol generally mirrors that of *C. neoformans* and relies on the severity of the systemic and CNS involvement:
*   **Without CNS involvement:** Oral [[Fluconazole]] is the drug of choice.
*   **With CNS involvement (e.g., [[Acute Bacterial Meningitis|Meningitis]]):**
    *   *Induction Phase (2 weeks):* Intravenous [[Amphotericin B]] ± oral [[Flucytosine]].
    *   *Maintenance Phase:* Lifelong maintenance therapy with Fluconazole (especially critical in immunocompromised patients to prevent clinical relapse).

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
