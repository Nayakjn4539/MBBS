---
status: pending
tags: []
subject: Microbiology
topic: Bacteriology
up: 168
---

# Francisella Tularensis

### Morphology and General Characteristics
*   **Agent:** Francisella tularensis is a small, pleomorphic, Gram-negative coccobacillus (measuring 0.3–0.7 µm × 0.2 µm).
*   **Staining:** Exhibits characteristic bipolar staining.
*   **Motility:** Non-motile.
*   **Capsule:** Possesses a lipid-rich polysaccharide capsule. While nontoxic, it acts as a major virulence factor.
*   **Growth requirements:** Strict aerobe. It is a highly fastidious organism.
*   **Intracellular survival:** It is a facultative intracellular parasite that survives and multiplies within host macrophages and other cells.

### Epidemiology and Transmission
Francisella tularensis causes a zoonosis primarily affecting rabbits, rodents, and other small animals. In humans, it causes [[Tularemia]] (also known as rabbit fever or deerfly fever).

*   **Reservoirs:** Persists in contaminated environments, wild mammals, domestic animals, and insect vectors. It is famously associated with rabbits and lemmings.
*   **Vectors:** Biting or blood-sucking insects, notably [[ticks]] and tabanid flies (deer flies).
*   **Modes of Transmission:** Humans are usually accidental and dead-end hosts. Infection occurs via:
    1.  Interaction with arthropod vectors (tick or fly bites).
    2.  Direct contact with infected wild or domestic animals (e.g., handling or skinning infected carcasses).
    3.  Ingestion of contaminated water or undercooked infected meat.
    4.  Inhalation of infective aerosols.
*   **Occupational Risk:** High risk for veterinarians, hunters, trappers, meat handlers, and domestic livestock workers. 
*   **Bioterrorism:** Classified as a **Category A agent of bioterrorism** due to its highly infectious nature via inhalation and low infective dose. 

> [!warning] Diagram Alert
> transmission routes of Francisella tularensis highlighting animal reservoirs, arthropod vectors, and human portals of entry

### Pathogenesis and Virulence Factors
*   **Capsule:** Protects the organism against [[Phagocytosis|phagocytosis]] and complement-mediated lysis.
*   **Intracellular survival:** Engulfed by [[macrophages]] but resists intracellular killing, allowing it to multiply and disseminate through the lymphatic system to the regional lymph nodes, and subsequently to various organs via the bloodstream.

### Clinical Manifestations of Tularemia
The clinical presentation, infectious dose, and incubation period depend on the virulence of the strain, portal of entry, and host immunity. The onset is usually abrupt, presenting with flu-like symptoms ([[fever]], chills, headache, myalgia, and fatigue).

| Clinical Form | Features and Portal of Entry |
| :--- | :--- |
| **Ulceroglandular tularemia** | Most common form (75–85% of cases). Characterized by a painful ulcerative lesion at the site of inoculation (e.g., hands/forearms from animal contact; trunk/legs from insect bites) with prominent regional lymphadenopathy. |
| **Pulmonary tularemia** | Results from direct inhalation of aerosols (common in laboratory workers) or hematogenous spread. Presents as [[atypical pneumonia]]. High mortality rate if left untreated. |
| **Oculoglandular tularemia** | Organism enters via the conjunctiva. Features severe purulent [[conjunctivitis]] accompanied by preauricular lymphadenopathy. |
| **Oropharyngeal tularemia** | Acquired by ingesting contaminated undercooked meat or water. Manifests as a membranous pharyngitis with cervical lymphadenopathy. |
| **Typhoidal tularemia** | Presents as a systemic typhoid-like illness without localized signs. |

**Mnemonic to remember Tularemia manifestations:** **U POOT**
*   **U**lceroglandular
*   **P**ulmonary
*   **O**culoglandular
*   **O**ropharyngeal
*   **T**yphoidal

### Laboratory Diagnosis
Because Francisella tularensis is highly infectious, laboratory isolation should be attempted cautiously, strictly under Biosafety level III (BSL-3) precautions to avoid laboratory-acquired infections. 

*   **Specimens:** Ulcer scrapings, lymph node biopsy, gastric washings, sputum, and [[blood]].
*   **Direct Microscopy:** Gram stain reveals small, pleomorphic Gram-negative coccobacilli. Often, organisms are scarce and difficult to visualize.
*   **Culture:** The organism is highly fastidious and fails to grow on ordinary media. It requires special cysteine-enriched media:
    *   **Blood cysteine glucose agar (BCG agar)**
    *   **Cysteine heart agar (CHAB agar)** supplemented with 9% heated sheep blood.
    *   **Buffered charcoal yeast extract agar (BCYE)**
    *   **Colony Morphology:** After aerobic incubation at 37°C for 2–4 days, colonies appear blue-gray, round, smooth, and slightly mucoid with a small zone of alpha-hemolysis.
*   **Serology:** The most common diagnostic method. Detection of agglutinating antibodies in patient's serum. A titer of 1:80 or higher is considered diagnostic. *Note: Can produce false-positive cross-reactions with Brucella agglutinins.*
*   **Molecular Methods:** [[Molecular Diagnostics|Polymerase chain reaction]] (PCR) can be utilized for rapid and specific confirmation.
*   **Animal Inoculation:** Intraperitoneal inoculation into guinea pigs or mice, though rarely performed due to hazards.

### Treatment and Prophylaxis
*   **First-line Treatment:** [[Aminoglycosides]], specifically [[Streptomycin]] or [[Gentamicin]], are the drugs of choice.
*   **Alternative Treatment:** [[Antibacterials that Cause misreading of m-RNA|Tetracycline]], [[Doxycycline]], or [[Ciprofloxacin]].
*   **Prevention & Control:**
    *   Avoidance of insect vectors (using repellents) and taking protective precautions when handling wild animals or animal products (e.g., wearing gloves).
    *   A live attenuated vaccine is available for individuals subjected to high occupational risk (e.g., laboratory personnel).
    *   Postexposure prophylaxis with Ciprofloxacin or Doxycycline is recommended following high-risk exposure (e.g., bioterrorism or laboratory accidents).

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
