---
status: pending
tags: []
subject: Pathology
topic: Mold Infections
up: 300
---

# Aspergilosis

# Aspergillosis

[[Aspergillosis]] is a broad spectrum of diseases caused by the ubiquitous environmental mold of the genus *[[Aspergillus]]*. While it rarely harms healthy individuals, it can cause severe, life-threatening opportunistic infections in immunocompromised patients. 

### Etiology and Transmission
*   **Most Common Pathogen:** *[[Aspergillus fumigatus]]*.
*   **Transmission:** Occurs via the inhalation of airborne *Aspergillus* spores, known as conidia.
*   **Portal of Entry:** The respiratory tract (lungs and nasal sinuses) is the primary site of entry and initial infection.

### Pathogenesis and Host Defense
The development of Aspergillosis depends primarily on the host's immune status.
*   **Inhalation and Immune Evasion:** The inhaled conidia are very small (approximately 2 to 3 µm), allowing them to easily reach the deep [[alveoli]]. Initially, the conidia are coated with hydrophobic proteins that mask their microbial molecules from the host's [[Natural Killer Cells|innate immune system]].
*   **Immune Recognition:** As the conidia germinate into hyphae, their surface molecules are exposed. Alveolar macrophages recognize the fungal elements through Toll-like receptor 2 (TLR2) and dectin-1 (a lectin that specifically recognizes beta-1,3-glucan in the fungal cell wall). 
*   **Normal Host Response:** Receptor activation stimulates phagocytes to ingest and destroy the conidia. If hyphae form, [[Leukocyte Classification#Neutrophils|neutrophils]] produce reactive oxygen intermediates that efficiently kill the fungal hyphae.
*   **Immunocompromised Host:** In patients with [[neutropenia]] or those on prolonged corticosteroid therapy, the cellular defenses are impaired. The conidia freely germinate into hyphae, which then invade the host tissues.
*   **Inflammatory Mediators:** Toll-like receptors trigger the release of pro-inflammatory mediators, including tumor necrosis factor (TNF), [[Cytokines|interleukin-1]] (IL-1), and various [[chemokines]]. 

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of Aspergillosis from inhalation of conidia to tissue invasion in the context of an immunocompromised host

### Clinical and Morphological Syndromes
Depending on the host's immune competence and pre-existing lung conditions, *Aspergillus* causes three major forms of pulmonary disease:

#### 1. Allergic Bronchopulmonary Aspergillosis (ABPA)
*   This represents a hypersensitivity reaction (allergy) to the *Aspergillus* antigens.
*   Typically occurs in otherwise healthy individuals, frequently those with pre-existing asthma.

#### 2. Colonizing Aspergillosis (Aspergilloma / Fungus Ball)
*   **Pathology:** Fungal growth in the respiratory tract with minimal to no tissue invasion. 
*   **Pathogenesis:** *Aspergillus* colonizes pre-existing lung cavities caused by prior diseases such as [[Tuberculosis#Pulmonary Tuberculosis|pulmonary tuberculosis]], [[bronchiectasis]], old pulmonary infarcts, or lung abscesses. 
*   **Morphology:** Proliferating masses of fungal hyphae mixed with proteinaceous debris form brownish "fungus balls" within the cavities. The surrounding tissue may show sparse inflammatory reaction or chronic inflammation with [[fibrosis]].
*   **Clinical Presentation:** Patients commonly present with recurrent [[Common Respiratory symptoms#Hemoptysis|hemoptysis]] (coughing up blood).

#### 3. Invasive Aspergillosis
*   **Host Profile:** Highly associated with immunosuppression, particularly profound neutropenia.
*   **Morphology:** Takes the form of a necrotizing pneumonia with sharply delineated, rounded, gray foci surrounded by hemorrhagic borders, often referred to as target lesions.
*   **Vascular Invasion:** *Aspergillus* has a strong propensity for angioinvasion (invading blood vessels). This directly causes areas of hemorrhage and tissue infarction superimposed on the necrotizing inflammatory tissue reactions. 
*   **Dissemination:** Widespread hematogenous spread can occur, heavily involving the heart valves and the brain.
*   **Rhinocerebral Disease:** In immunosuppressed individuals, *Aspergillus* can cause severe rhinocerebral infection that morphologically mimics [[Mucormycosis]].

### Microscopic Diagnosis and Histopathology

| Feature | Description |
| :--- | :--- |
| **Hyphal Morphology** | Septate filaments (presence of cross-walls within the hyphae). |
| **Hyphal Thickness** | Typically 5 to 10 µm thick. |
| **Branching Pattern** | Regular branching at acute angles (typically 40 to 45 degrees). |
| **Reproductive Structures** | Fungal fruiting bodies may be seen, usually only when the organism is exposed to air in lung cavities. |
| **Special Stains** | Clearly visualized using Gomori methenamine silver stain (GMS) and Periodic acid-Schiff stain (PAS). |

> **Mnemonic for *Aspergillus* Morphology:**
> **AAA**
> **A**spergillus has **A**cute **A**ngle branching and is highly **A**ngioinvasive.

> [!warning] Diagram Alert
> Microscopic drawing comparing the acute-angle branching septate hyphae of Aspergillus versus the right-angle branching, broad, non-septate hyphae of Mucor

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
