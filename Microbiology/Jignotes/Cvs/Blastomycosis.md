---
status: pending
tags: []
subject: Microbiology
topic: Cvs
up: 504
---
# Blastomycosis

### Etiology and Overview
Blastomycosis (also known as Gilchrist's disease or North American blastomycosis) is a systemic granulomatous disease caused by *[[Blastomycosis|Blastomyces dermatitidis]]*. It is a dimorphic fungus, meaning it exists as a mold in the environment at 25°C and converts to a yeast form in host tissues at 37°C.

### Epidemiology
*   **Geographic Distribution:** It is highly endemic in North America, particularly in states bordering the Ohio River and Mississippi River valleys. 
*   **Habitat:** The fungus resides in soil and decaying organic matter.

### Pathogenesis & Cardiovascular (CVS) Dissemination
While primarily a respiratory pathogen, *Blastomyces dermatitidis* heavily utilizes the cardiovascular system for systemic spread:
*   **Primary Infection:** Spores (microconidia) become airborne and are inhaled into the lungs, where they germinate and transform into large, thick-walled yeast cells. 
*   **Hematogenous Dissemination:** Once the primary pulmonary infection is established, the fungal elements travel via the bloodstream (systemic circulation) to seed multiple distant organs.
*   **Systemic Inflammatory Response:** Its presence in the blood and systemic tissues makes it a recognized infectious cause of [[Fever of Unknown Origin]] (FUO). 

### Clinical Manifestations
Because of its hematogenous spread, blastomycosis can manifest in virtually any organ system, though it has high affinity for specific sites:

*   **Lungs (Primary Site):** Causes endemic pneumonia which may be asymptomatic or present as a chronic cough. Chest radiographs often reveal a diffuse reticulonodular infiltrate or an opaque mass.
*   **Skin:** The second most common site of infection. Presents as painless, verrucous (warty) lesions or ulcers that may mimic [[squamous cell carcinoma]].
*   **Bone:** Causes fungal osteomyelitis.
*   **Genitourinary Tract:** Hematogenous spread in men often uniquely afflicts the prostate and epididymis.
*   **Central Nervous System (CNS):** Occurs in ~40% of patients with [[AIDS]] and presents as [[brain abscess]], epidural abscess, and meningitis. 

### Laboratory Diagnosis
Accurate diagnosis is heavily dependent on microscopic visualization and culture confirmation. 

> [!warning] Diagram Alert
> Histopathological appearance of Blastomyces dermatitidis showing thick-walled yeast cells with single broad-based budding (figure of 8 appearance) inside a tissue biopsy

| Diagnostic Method | Findings / Characteristics |
| :--- | :--- |
| **Direct Microscopy** | Histopathological staining of tissue biopsies, sputum, or pus reveals large (8–15 µm), thick-walled round yeast cells. |
| **Hallmark Appearance** | Features a single broad-based budding, classically described as a "**figure of 8 appearance**". |
| **Culture at 25°C** | Grows as a mycelial (mold) form containing hyphae with small pear-shaped conidia. |
| **Culture at 37°C** | Demonstrates characteristic mold-to-yeast conversion on enriched media (like BHI agar). |

### Treatment
The choice of antifungal therapy depends on the severity of the disease and whether the CNS is involved.
*   **Mild to Moderate Disease:** Oral *[[Itraconazole]]* is the drug of choice.
*   **Severe, Disseminated, or CNS Disease:** *[[Amphotericin|Liposomal amphotericin B]]* is the primary treatment. 

### 💡 Mnemonic for Blastomycosis: **B-L-A-S-T**
*   **B** - **Broad-based budding** ("Figure of 8")
*   **L** - **Lungs** (Primary site of infection)
*   **A** - **America** (Endemic to Ohio & Mississippi river valleys)
*   **S** - **Skin & Skeleton** (Disseminates via bloodstream to skin and bones)
*   **T** - **Treatment** is Itraconazole / Amphotericin B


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
