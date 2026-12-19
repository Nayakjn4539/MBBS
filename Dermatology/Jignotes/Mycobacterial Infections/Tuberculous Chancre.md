---
status: pending
tags: []
subject: Dermatology
topic: Mycobacterial Infections
up: 66
---

# Tuberculous Chancre

### Tuberculous Chancre (Primary Inoculation Tuberculosis)

Tuberculous chancre is a rare form of primary exogenous [[cutaneous tuberculosis]] that occurs following the direct inoculation of *[[Mycobacterium tuberculosis]]* into the skin or mucosa of a host who has no prior immunity or sensitization to the organism.

#### Pathogenesis and Etiology
*   **Causative Agent:** *Mycobacterium tuberculosis*.
*   **Mechanism of Entry:** Direct inoculation from an exogenous source into the skin of a **nonsensitized individual**.
*   **Portal of Entry:** Minor trauma, [[Abrasion Collar|abrasions]], or any break in the continuity of the skin serves as the entry point.

#### Clinical Features
*   **Sites of Predilection:** Typically involves areas highly amenable to trauma, most commonly the face and the extremities.
*   **Primary Lesion Timeline:**
    *   **2 to 4 weeks post-inoculation:** A small papule or nodule develops at the inoculation site.
    *   This lesion slowly evolves into an indolent, firm, nontender, and sharply delimited ulcer (the tuberculous chancre).
*   **Lymphatic Involvement:**
    *   **3 to 8 weeks post-inoculation:** The tubercle bacilli travel to the regional lymph nodes, resulting in painless tuberculous lymphadenopathy.
*   **The Cutaneous Ghon Complex:** The presentation of a tuberculous chancre, associated lymphangitis, and regional lymphadenopathy is considered the cutaneous prototype of primary inoculation, functionally analogous to the pulmonary Ghon's complex.

> [!warning] Diagram Alert
> timeline flowchart of the development of tuberculous chancre showing initial inoculation, subsequent ulcer formation at 2-4 weeks, and the development of regional lymphadenopathy at 3-8 weeks

#### Immunological Evolution
*   **Bacterial Load:** In its initial stages, the tuberculous chancre represents a multibacillary form of the disease (high bacterial load), and cultures are frequently positive.
*   **Seroconversion:** Conversion to a positive intradermal purified protein derivative (PPD) or tuberculin skin test coincides temporally with the development of the [[lymphadenitis]] (3 to 8 weeks).
*   **Host Response:** As host [[Cell Mediated Immunity]] develops, the tuberculin skin test turns positive, and the number of organisms demonstrable on skin biopsy diminishes significantly.

#### Histopathology
The microscopic findings of tuberculous chancre vary strictly according to the evolutionary stage of the lesion:

*   **Early Stage (First 2 weeks):**
    *   Characterized by a marked inflammatory response predominantly composed of polymorphonuclear leukocyte neutrophils (PMNs).
    *   The infiltrate is punctuated by areas of [[Tissue Necrosis|necrosis]] and abscess formation.
    *   Numerous tubercle bacilli are easily identifiable.
*   **Late Stage (3 to 6 weeks later):**
    *   Coincides with tuberculin sensitivity conversion.
    *   The infiltrate transitions to a granulomatous pattern. [[Lymphocytes]], epithelioid cells, and Langhans giant cells appear, completely replacing the PMNs.
    *   Distinct tubercles develop, and caseation necrosis becomes evident.
    *   The tubercle bacilli become very sparse and difficult to demonstrate.

#### Differential Diagnosis
The primary differential diagnosis extends across the spectrum of **chancriform conditions** caused by deep fungal or bacterial organisms. 

**Mnemonic to remember Chancriform Lesions:** 
**"SPLAT C**hancres **H**ardly **B**other **N**one"
*   **S** - [[Syphilis]] (Primary chancre)
*   **P** - Pyogenic granuloma
*   **L** - [[Leishmaniasis]]
*   **A** - Atypical mycobacterial disease
*   **T** - [[Tularemia]]
*   **C** - [[Bartonella Henselae|Cat-scratch disease]]
*   **H** - [[Histoplasmosis]]
*   **B** - [[Blastomycosis]]
*   **N** - [[Nocardiosis]]

| Pathogen Type | Differential Diagnoses to Consider |
| :--- | :--- |
| **Bacterial** | Syphilis, tularemia, nocardiosis, [[yaws]], atypical mycobacterial disease, cat-scratch disease |
| **Fungal** | [[Sporotrichosis]], blastomycosis, histoplasmosis, [[coccidioidomycosis]] |
| **Parasitic** | Leishmaniasis |
| **Vascular/Reactive** | Pyogenic granuloma |

#### Fate and Complications
*   **Resolution:** The primary lesion usually heals spontaneously with residual scarring.
*   **Progression:** In some instances, the lesion may persist or morph into secondary forms of cutaneous tuberculosis, such as [[lupus vulgaris]] or [[tuberculosis verrucosa cutis]].
*   **Lymph Node Breakdown:** The affected regional lymph nodes may undergo secondary breakdown and caseation, producing overlying skin involvement known as [[scrofuloderma]].
*   **Hypersensitivity:** Occasionally, hypersensitivity reactions like [[erythema nodosum]] may develop during the course of the infection.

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
