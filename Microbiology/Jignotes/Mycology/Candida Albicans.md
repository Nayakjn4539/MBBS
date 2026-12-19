---
status: pending
tags: []
subject: Microbiology
topic: Mycology
up: 250
---

# Candida Albicans

### Morphology and General Characteristics
Candida albicans is a yeast-like fungus and a major opportunistic pathogen in humans. 

*   **Morphology:** It exists as a population of single, unconnected, spheroid cells that reproduce by budding. They appear as gram-positive oval budding yeast cells measuring 4–6 µm in size.
*   **Dimorphism:** Although typically considered a yeast, Candida albicans is a dimorphic fungus capable of forming a true mycelium as well as pseudohyphae (chains of elongated cells with constrictions at the septa).
*   **Habitat:** It is a ubiquitous component of the normal body flora, commonly colonizing the skin, mouth, [[vagina]], and intestines.

> [!warning] Diagram Alert
> Illustration showing the morphological differences between typical budding yeast cells, pseudohyphae with constrictions at septa, and true hyphae without constrictions

### Pathogenesis and Virulence Factors
Infection typically occurs when competing bacterial flora are suppressed (e.g., following the use of broad-spectrum antibiotics) or when the host becomes immunocompromised, allowing the yeast to overgrow. 

Key [[Bacillus Anthracis#Virulence Factors|virulence factors]] include:
*   **Adhesins:** Facilitate strong adhesion to skin and mucosal epithelial surfaces.
*   **Tissue-degrading enzymes:** Extracellular secretion of aspartyl proteinases and serine proteinases assists in host tissue invasion.
*   **Pyrogenic toxins:** Glycoprotein extracts from the fungal cell wall exhibit pyrogenic activity similar to bacterial [[Mechanisms of Bacterial Injury#Endotoxins|endotoxins]].
*   **Morphological switching:** The unique ability to transform from yeast to pseudohyphae and hyphae is highly associated with tissue invasion; the presence of pseudohyphae in clinical specimens usually indicates active infection.

### Clinical Manifestations (Candidiasis)
Clinical presentation varies widely depending on the anatomical site and the degree of host immunoincompetence.

| Clinical Syndrome | Description & Presentation |
| :--- | :--- |
| **[[Candidiasis-Oral\|Oral candidiasis]] (Thrush)** | Presents as raised, creamy white plaques on the oral mucosa, [[tongue]], or gums. Lesions can become confluent, ulcerated, and spread to the throat. |
| **Esophageal candidiasis** | Downward spread of oral thrush into the esophagus. This is considered a hallmark indicator of progression from [[HIV  AIDS\|HIV infection]] to acquired immune deficiency syndrome (AIDS). |
| **Vulvovaginal candidiasis** | Presents with severe itching and burning pain of the [[vulva]] and vagina, accompanied by a thick, curdy white discharge with a yeasty or ashy smell. |
| **[[Candidiasis-Cutaneous#Cutaneous Candidiasis\|Cutaneous candidiasis]]** | Characterized by weeping, inflamed skin patches. May also present as a candidid reaction (an allergic response to fungal metabolites characterized by vesicular lesions, often in web spaces). |
| **[[Systemic candidiasis]]** | Life-threatening dissemination occurring in debilitated patients, cancer patients with [[neutropenia]], and those with long intravenous catheters. Can involve the [[Right-Sided Heart Failure#Gastrointestinal Tract\|gastrointestinal tract]], kidneys, liver, [[spleen]], meninges, and heart valves. |
| **Nosocomial candidiasis** | Represents ~15% of [[nosocomial infections]] in ICUs. Commonly causes [[Treatment of Urinary Tract Infections\|urinary tract infections]] associated with indwelling urinary catheters. |

### Laboratory Diagnosis
Accurate diagnosis relies on direct microscopic visualization and culture identification.

#### 1. Specimen Collection
Depending on the infection site, samples may include whitish mucosal patches, skin scrapings, nail clippings, sputum, urine, [[cerebrospinal fluid]], or [[blood]].

#### 2. Microscopy
*   **Potassium hydroxide preparation (KOH mount):** Treatment with 10% KOH dissolves host cells and background material, sparing fungi to reveal budding yeast and pseudohyphae.
*   **Gram stain:** Organisms strongly retain the crystal violet dye, appearing as gram-positive oval budding yeast cells.

#### 3. Culture Characteristics
*   **Sabouraud dextrose agar (SDA):** Colonies appear in 1–2 days and are characterized as creamy white, smooth, and pasty with a distinctive yeasty odor.
*   **Methods for detection of bacteraemia:** Can be grown in standard automated blood culture bottles for systemic infections.

#### 4. Specific Identification Tests
*   **Germ Tube Test (GTT):** Highly specific for *C. albicans*. When incubated in serum at 37°C for a few hours, the yeast produces short, non-septated germ tubes.
*   **Dalmau plate culture:** Cultivation on cornmeal agar stimulates the organism to produce characteristic thick-walled chlamydospores.
*   **CHROMagar:** A differential medium where various *Candida* species produce distinct colors. *C. albicans* characteristically produces light-green colonies.
*   **Biomarkers:** Detection of Beta-D-glucan in serum serves as an important marker for invasive candidiasis and other opportunistic mycoses. Tests for specific metabolites like [[mannitol]] and arabinitol can also be utilized.

**Mnemonic for *Candida albicans* Identification:** 
**C-G-C**
*   **C**HROMagar shows **C**olor Green
*   **G**erm tube test positive
*   **C**hlamydospores on **C**ornmeal agar

### Treatment and Management
Antifungal selection is determined by the severity and anatomical location of the infection.

*   **Mild Cutaneous and Oral Infections:** Treated with topical azole antifungals such as [[clotrimazole]] or polyenes like [[nystatin]].
*   **Esophageal and Vulvovaginal Infections:** Systemic therapy with oral [[fluconazole]] is the drug of choice.
*   **Systemic or Disseminated Disease:** Requires aggressive intravenous therapy. Options include [[amphotericin B]] (often combined with [[flucytosine]]), or [[echinocandins]] (such as [[caspofungin]], [[micafungin]], or [[anidulafungin]]) which are especially useful for azole-resistant strains.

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
