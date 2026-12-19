---
status: pending
tags: []
subject: Microbiology
topic: Introduction To Mycology
up: 228
---

# Types Of Hyphae

Hyphae (singular: hypha) are long, branching, tubular, filament-like structures that form the basic structural unit of molds (filamentous fungi). A tangled, densely packed mass of hyphae forms the vegetative body of the fungus, known as the mycelium. The walls of these structures are predominantly composed of chitin and glucan.

> [!warning] Diagram Alert
> flowchart showing the classification of hyphae based on septation, pigmentation, and specialized morphological forms

#### Classification Based on Septation
The presence or absence of cross-walls (septa) is a primary distinguishing feature used in the microscopic identification of molds.

**1. Septate Hyphae**
*   **Structure:** Characterized by the presence of transverse walls (septa) that partition the tubular structure into individual cellular segments. 
*   **Cytoplasmic continuity:** The septa are typically perforated with central pores, allowing the free passage of nuclei and cytoplasm between adjacent segments.
*   **Morphology:** Generally narrow in width.
*   **Examples:** Found in most medically important fungi, including Aspergillus species, Dermatophytes, and Madurella mycetomatis.

**2. Aseptate Hyphae (Non-septate Hyphae)**
*   **Structure:** Lack regular transverse walls, resulting in a continuous, uninterrupted tube.
*   **Nucleation:** The cytoplasm contains multiple nuclei, a state referred to as a coenocyte (multinucleated mass of continuous cytoplasm).
*   **Morphology:** Appear as broad, ribbon-like filaments. 
*   **Examples:** Characteristic of Zygomycetes (e.g., [[Mucormycosis|Mucor]], Rhizopus, and Absidia).

---

#### Classification Based on Pigmentation
The coloration of the fungal cell wall under a light microscope helps differentiate clinical isolates.

*   **Hyaline Hyphae:** Non-pigmented, colorless, or transparent under the microscope. 
    *   *Examples:* [[Aspergillus]], Dermatophytes.
*   **Phaeoid Hyphae (Dematiaceous Hyphae):** Darkly pigmented, appearing brown, black, or olive-green due to the presence of melanin in their cell walls.
    *   *Examples:* Cladosporium, Phialophora, Exophiala jeanselmei.

---

#### True Hyphae vs. Pseudohyphae
Differentiating between true and false hyphae is crucial for identifying yeast-like fungi.

| Feature | True Hyphae | Pseudohyphae |
| :--- | :--- | :--- |
| **Origin** | Originate from a spore via apical elongation. | Originate from budding yeast cells that fail to detach. |
| **Structure** | Uniform width throughout, with parallel walls. | Arranged in a chain of elongated cells. |
| **Septations** | True septa present without any constrictions at the cross-walls. | Show prominent constrictions (pinched-in appearance) at the septal junctions. |
| **Branching** | Branches typically arise strictly below the septa. | Branches typically arise directly at the septal constrictions. |
| **Pathogen Example** | Aspergillus species, Dermatophytes. | [[Candida albicans]] and other Candida species. |

> [!warning] Diagram Alert
> side-by-side drawing comparing the parallel walls of true hyphae versus the pinched-in constrictions of pseudohyphae

---

#### Specialized Hyphal Structures
Certain fungi, particularly the Dermatophytes (which infect keratinized tissues), develop uniquely shaped hyphal structures that aid in morphological identification.

1.  **Spiral Hyphae:** Coiled or corkscrew-like terminal ends of hyphae. (Classically seen in *Trichophyton mentagrophytes*).
2.  **Racquet Hyphae:** Hyphae that exhibit a club-shaped enlargement at one end of each segment, resembling a tennis racquet.
3.  **Favic Chandeliers:** Broad, terminal hyphal branches with blunt ends that resemble the antlers of a buck or a chandelier. (Highly characteristic of *Trichophyton schoenleinii*).

---

#### Diagnostic Clues: Angulation & Thickness
In clinical histopathology (e.g., assessing tissue invasion in lungs or sinuses), observing the branching angle and thickness is a high-yield diagnostic tool.

| Feature | [[Aspergillosis]] | Mucormycosis (Zygomycosis) |
| :--- | :--- | :--- |
| **Hyphal Thickness** | Narrow | Broad, ribbon-like |
| **Septation** | Prominent Septate hyphae | Aseptate hyphae (or sparsely septate) |
| **Branching Angle** | Acute angle (≈ 45 degrees) dichotomous branching | Obtuse angle or right angle (≈ 90 degrees) irregular branching |
| **Pathogens** | [[Aspergillus fumigatus]], [[Aspergillus flavus]] | Rhizopus, Mucor, Absidia |

> **Mnemonic for Fungal Branching:**
> *   **A**spergillus = **A**cute Angle
> *   **M**ucor = **M**ighty broad with right/obtuse angles.
> *   **RAM** causes Mucormycosis = **R**hizopus, **A**bsidia, **M**ucor (Broad, Aseptate).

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
