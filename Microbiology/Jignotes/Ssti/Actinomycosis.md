---
status: pending
tags: []
subject: Microbiology
topic: Ssti
up: 576
Date: 2026-09-18
Time: 19:15
video link:
---

# Actinomycosis

Actinomycosis is a chronic, suppurative, and granulomatous skin and soft tissue infection (SSTI) characterized by the formation of multiple [[abscesses]], draining sinuses, and the discharge of characteristic sulfur granules.

### Etiology and Microbiology
The infection is primarily caused by **Actinomyces israelii**, although other species like *Actinomyces naeslundii* and *Actinomyces odontolyticus* can also be implicated. 

*   **Morphology:** They are [[Bacterial Classification#Gram-Positive Bacilli|gram-positive bacilli]] that are non-motile, non-sporing, and non-capsulated. Though true bacteria, they form a mycelial network of branching filaments resembling fungi.
*   **Oxygen Requirement:** Obligate anaerobes (or microaerophilic).
*   **Acid-Fastness:** They are **non-acid-fast bacteria** (a key differentiator from *[[Nocardia]]*).
*   **Habitat:** They are harmless commensals of the [[oral cavity]], [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]], and female genital tract.

> [!warning] Diagram Alert
> schematic drawing showing branching filamentous gram positive bacilli forming a mycelial network

### Pathogenesis
Because Actinomyces species are part of the normal human flora, infections are exclusively endogenous. 

1.  **Triggering Event:** A breach in the anatomical barrier (e.g., dental extraction, facial trauma, or poor dental hygiene) allows the bacteria to enter deeper tissues.
2.  **Anaerobic Environment:** The bacteria replicate in an anaerobic niche, often facilitated by co-infecting aerobic bacteria that consume local oxygen.
3.  **Inflammatory Response:** The host mounts a mixed inflammatory response, leading to a painless, indurated, "wooden" fibrotic swelling.
4.  **Sinus Tract Formation:** The granulomatous lesions eventually break down, forming multiple cutaneous fistulas or draining sinuses that discharge pus. 
5.  **Granule Extrusion:** The pus contains distinct, hard, yellow microcolonies of the bacteria known as **sulfur granules**.

### Clinical Manifestations
Actinomycosis often mimics [[Tumors of Nasal Cavity#Malignant Tumors|malignant tumors]] due to its hard, indurated, and slow-growing nature. It ignores tissue planes, destroying surrounding tissues and bone.

#### 1. Cervicofacial Actinomycosis (Most Common)
*   Account for the majority of SSTI presentations.
*   Classically known as **"lumpy jaw"**.
*   **Presentation:** Presents as a painless, slow-growing, hard, indurated mass at the angle of the [[mandible]] or upper neck. 
*   **Progression:** Over time, it develops multiple cutaneous fistulas draining purulent fluid containing sulfur granules.

#### 2. Other Clinical Forms
*   **Thoracic Actinomycosis:** Results from aspiration of oropharyngeal secretions. Leads to pulmonary infiltrates, [[pleural effusion]], and potential extension through the chest wall (forming sinuses on the chest).
*   **Abdominal/Pelvic Actinomycosis:** Follows a ruptured appendix or bowel surgery. The pelvic form is heavily associated with prolonged use of intrauterine contraceptive devices (IUDs).
*   **Disseminated Actinomycosis:** Rare hematogenous spread leading to multiple nodules in the [[Anantomical development of lungs|lungs]], liver, and brain.

### Laboratory Diagnosis

#### Specimen Collection
*   Pus from draining sinuses (best collected with a sterile loop or gauze).
*   Tissue biopsies from deep lesions.

#### Direct Microscopy
*   **Macroscopic:** Sulfur granules are hard, yellowish-white, and not easily emulsifiable.
*   **Gram Stain:** Crushed granules reveal a dense network of thin, branching, gram-positive filaments radiating from a central core.
*   **Modified Acid-Fast Stain:** Organisms are completely non-acid-fast.

#### Histopathology
*   **Hematoxylin and Eosin stain (H&E):** Reveals a granulomatous reaction with a central purulent area. 
*   **Sun-Ray Appearance:** The periphery of the granule features eosinophilic clubs surrounding basophilic filaments and inflammatory cells.

> [!warning] Diagram Alert
> microscopic view of crushed sulfur granule showing sun ray appearance with radiating eosinophilic clubs

#### Culture (Gold Standard)
*   **Conditions:** Requires strict anaerobic incubation for up to 2 weeks at 37°C.
*   **Solid Media (e.g., Brain Heart Infusion agar):** Produces characteristic **molar tooth colonies** (spidery, nodular colonies).
*   **Liquid Media (e.g., Thioglycollate broth):** Grows as discrete **fluffy balls** at the bottom of the tube with a clear supernatant.

### Differential Diagnosis: Actinomyces vs. Nocardia

| Feature | Actinomyces | Nocardia |
| :--- | :--- | :--- |
| **Habitat** | Normal human flora (endogenous) | Soil/Environment (exogenous) |
| **Oxygen Requirement** | Anaerobe | Obligate aerobe |
| **Acid-Fastness** | Non-acid-fast | Partially acid-fast |
| **Granules in Pus** | Sulfur granules (hard) | Soft, lobulated granules |
| **Colony Morphology** | Molar tooth colonies | Creamy, wrinkled, pink/orange colonies |
| **Treatment of Choice** | [[Antibacterials that Inhibit Cell Wall Synthesis\|Penicillin]] | [[Sulfonamides]] / [[Cotrimoxazole]] |

### Treatment and Management
*   **Antibiotic Therapy:** **Penicillin** is the drug of choice. Due to the dense, fibrotic nature of the lesions and poor drug penetration, therapy must be prolonged (often high-dose IV for 2-6 weeks, followed by oral therapy for 6-12 months).
*   **Alternative Drugs:** [[Antibacterials that Cause misreading of m-RNA|Tetracycline]], Macrolides, or [[Clindamycin]] (for penicillin-allergic patients).
*   **Surgical Intervention:** Excision of necrotic tissue and surgical drainage of the abscesses are frequently required to limit the spread of infection.

### Mnemonics to Remember

**"SNAP"** (For distinguishing Actinomyces and Nocardia treatment)
*   **S**ulfonamides – **N**ocardia
*   **A**ctinomyces – **P**enicillin

**"JAWS"** (For Actinomycosis clinical profile)
*   **J**aw involvement (lumpy jaw)
*   **A**naerobic organism
*   **W**ooden, hard, painless swelling
*   **S**ulfur granules in draining sinuses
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
