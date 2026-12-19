---
status: pending
tags: []
subject: Microbiology
topic: Mycology
up: 247
---

# Sporothrix Schenkii

# Sporothrix schenckii

Sporothrix schenckii is a medically important dimorphic fungus responsible for causing a chronic subcutaneous mycosis known as [[sporotrichosis]]. Because it is classically associated with traumatic inoculation from plant materials, it is widely referred to as Rose Gardener's disease. 

### Epidemiology and Transmission
*   **Habitat:** The organism is a ubiquitous saprophyte found in soil and decaying vegetations such as wood, bark, and leaves.
*   **Mode of Transmission:** Infection primarily occurs via transcutaneous inoculation (traumatic implantation) of the fungus into the skin, typically through minor injuries like a prick from a rose thorn.
*   **Risk Factors:** Certain occupations and habits increase the risk of exposure, particularly for farmers, gardeners, and individuals walking barefoot.

### Clinical Manifestations
The clinical spectrum of sporotrichosis depends largely on the host's immune status and the site of inoculation. 

*   **Cutaneous-lymphatic sporotrichosis:** This is the most common presentation. It typically begins as a painless nodule at the site of inoculation that eventually breaks down to form a granulomatous ulcer. Following this primary lesion, secondary subcutaneous nodules develop linearly along the path of the draining lymphatics. 
*   **Disseminated sporotrichosis:** Spread to distant sites (such as bone, joints, or central nervous system) is rare but can occur in immunocompromised hosts, particularly those with deficiencies in T-cell function or [[Cell Mediated Immunity]] (e.g., AIDS, lymphoma).

### Laboratory Diagnosis
The diagnosis of sporotrichosis relies on the demonstration of the dimorphic properties of the fungus, meaning it exists as a yeast at body temperature (37°C) and as a mold at room temperature (25°C).

*   **Specimen Collection:** Pus, aspirates from subcutaneous nodules, curettage, or swabbing from ulcers are commonly collected.
*   **Direct Microscopy & Histopathology:**
    *   Using a [[KOH Mount|potassium hydroxide]] (KOH) mount or calcofluor white stain, elongated yeast cells (3-5 µm in diameter) may be observed, though sensitivity is generally low.
    *   Histopathological staining (e.g., hematoxylin and eosin stain) of tissue sections frequently reveals characteristic cigar-shaped asteroid bodies.
*   **Culture:** 
    *   When inoculated onto Sabouraud dextrose agar (SDA) and incubated at 25°C, the organism grows in its mycelial form.
    *   **Microscopic mold appearance:** LPCB (Lactophenol Cotton Blue) mounts reveal slender, delicate septate hyphae with conidia arranged in a characteristic flower-like pattern or rosette at the tips of the conidiophores.

> [!warning] Diagram Alert
> Schematic diagram showing the dimorphism of Sporothrix schenckii: elongated cigar-shaped yeast cells/asteroid bodies on one side, and slender septate hyphae with rosette or flower-like conidial arrangements on the other side

### Morphological Forms of *Sporothrix schenckii*

| Feature | Yeast Phase | Mycelial (Mold) Phase |
| :--- | :--- | :--- |
| **Temperature** | 37°C (in vivo/tissue) | 25°C (in vitro/culture) |
| **Microscopic Appearance** | Cigar-shaped yeast cells (3-5 µm) | Slender septate hyphae |
| **Special Structures** | Asteroid bodies (surrounded by eosinophilic rays) | Conidia in a flower-like pattern (rosette) |

### Treatment
The management of sporotrichosis requires prolonged antifungal therapy. 
*   **Drug of Choice:** Oral [[itraconazole]] is the primary treatment for most cutaneous and lymphocutaneous forms. 
*   **Severe/Disseminated Disease:** Intravenous [[Amphotericin|liposomal amphotericin B]] is recommended for severe, life-threatening, or disseminated infections.

### Mnemonic
To easily remember the key features of *Sporothrix schenckii*, remember the word **ROSE**:
*   **R**ose gardener's disease (caused by traumatic inoculation from thorns)
*   **O**val, cigar-shaped yeasts (seen in tissue at 37°C)
*   **S**ubcutaneous nodules along draining lymphatics
*   **E**osinophilic asteroid bodies in tissue / **E**xquisite flower-like pattern in mold culture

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
