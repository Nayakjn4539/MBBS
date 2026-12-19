---
status: pending
tags: []
subject: Microbiology
topic: Cns
up: 480
---

# Cryptococcal meningitis

### Etiology and Epidemiology

Cryptococcal meningitis is a severe, potentially fatal central nervous system infection caused by encapsulated, budding yeast cells belonging to the genus *Cryptococcus*. The disease is primarily an opportunistic infection, especially prevalent and severe in AIDS patients when the CD4+ T cell count drops below 100 cells/ÂµL. 

| Species | Habitat / Source | Geographic Distribution | Target Population |
| :--- | :--- | :--- | :--- |
| **[[Cryptococcus neoformans]]** | Soil contaminated with pigeon droppings and avian excreta | Worldwide | Primarily immunocompromised patients (though 20% have no obvious defect) |
| **[[Cryptococcus gattii]]** | Eucalyptus trees | Tropical and subtropical regions | Immunocompetent and immunosuppressed hosts |

### Virulence Factors and Pathogenesis

The pathogenicity of *Cryptococcus* is heavily dependent on several structural and enzymatic features that allow it to evade the host immune system and cross the Blood-Brain Barrier.

*   **Polysaccharide capsule**: The principal virulence factor. It is highly anti-phagocytic and inhibits local host immune responses.
*   **[[Melanin]] production**: Facilitated by the enzyme phenyl oxidase, melanin protects the yeast from oxidative stress within host phagocytes.
*   **Enzymes**: Secretion of phospholipase and urease aids in tissue invasion and survival.
*   **CNS Invasion**: The unique feature of *Cryptococcus* is its ability to cross the blood-brain barrier. This is achieved either by direct migration across the [[Mechanisms maintining Fluidity of Blood|endothelium]] or by hitching a ride inside host [[macrophages]]â€”a mechanism aptly termed the **"Trojan horse"** mechanism.

### Clinical Manifestations

The initial entry point is the respiratory tract, where it often causes a mild, subclinical pulmonary cryptococcosis. The infection subsequently disseminates via the bloodstream to the meninges and brain. 

1.  **[[Acute Bacterial Meningitis|Chronic meningitis]]**: Characterized by progressive headache, [[fever]], altered mental status, and sensory or memory loss.
2.  **Neurological Deficits**: Patients frequently experience cranial nerve paresis.
3.  **Ocular Complications**: Vision loss is a common complication due to direct optic nerve involvement or elevated intracranial pressure.

### Laboratory Diagnosis

Rapid and accurate diagnosis is critical, as untreated cryptococcal meningitis is fatal.

> [!warning] Diagram Alert
> flowchart showing the stepwise laboratory diagnosis of cryptococcal meningitis from csf collection to antigen detection and culture

#### 1. Cerebrospinal Fluid (CSF) Analysis
*   **Appearance**: May be clear and colorless, or slightly cloudy.
*   **Biochemistry**: Markedly decreased CSF glucose and elevated CSF protein.
*   **Cytology**: Characterized primarily by elevated [[lymphocytes]] (mononuclear cells), though polymorphonuclear leukocytes may sometimes be seen in the initial stages.

#### 2. Direct Microscopy
*   **India ink preparation**: A negative staining technique where a drop of centrifuged [[cerebrospinal fluid]] is mixed with India ink. Displays budding yeast cells surrounded by a large, clear, refractive halo (the capsule) that displaces the ink particles. False negatives are common.
*   **Gram stain**: Organisms appear as Gram-positive, oval budding yeast cells.
*   **Special Stains**:
    *   **Mucicarmine stain** and **Alcian blue stain**: Used to specifically demonstrate the polysaccharide capsule.
    *   **Masson-Fontana stain**: Used to highlight melanin production in the yeast cell wall.

#### 3. Antigen Detection
*   **Latex agglutination test**: Detects capsular antigens directly in the cerebrospinal fluid or serum. It is a rapid diagnostic tool with highly sensitive (up to 95%) and specific results, largely replacing direct microscopy as the initial test of choice.

#### 4. Culture
*   **Sabouraud dextrose agar (SDA)**: When incubated at 25Â°C or 37Â°C, the fungus grows as creamy white, mucoid colonies (the mucoid appearance is due to the thick capsule).
*   **Bird seed agar**: Specific for *Cryptococcus*. It yields distinctive brown colonies because the yeast utilizes the substrate to produce melanin via phenyl oxidase.

### Treatment and Prevention

Management of cryptococcal meningitis requires aggressive and prolonged antifungal therapy, typically divided into induction and maintenance phases, especially in HIV-infected patients.

| Treatment Phase | Target Patient Group | Antifungal Regimen | Duration/Notes |
| :--- | :--- | :--- | :--- |
| **Induction Phase** | CNS involvement (especially in HIV+) | [[Amphotericin B]] (or [[Amphotericin\|Liposomal amphotericin B]]) Â± [[Flucytosine]] | 2 weeks |
| **Maintenance Phase** | CNS involvement (Post-induction) | Oral [[Fluconazole]] | Lifelong (to prevent recurrence in AIDS) |
| **Primary Prophylaxis** | AIDS patients with CD4 < 100 cells/ÂµL | Oral Fluconazole | Preventative measure |
| **Non-CNS Disease** | Mild pulmonary infection | Oral Fluconazole | Depends on clinical resolution |

### Funny & Easy Mnemonic

To remember the key high-yield features of *Cryptococcus*, think of the word **"CRYPT"**:
*   **C** - **Capsule** (Polysaccharide) and **Cerebrospinal fluid** (primary site of fatal infection)
*   **R** - **Round budding yeast** (Not a mold or dimorphic fungus)
*   **Y** - **[[Yeast]]** that lives in pigeon poop
*   **P** - **Pigeon droppings** & **Phenyl oxidase** (responsible for melanin production)
*   **T** - **Trojan horse** (crosses blood-brain barrier inside macrophages) & **Treatment** combines Amphotericin B + Flucytosine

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
