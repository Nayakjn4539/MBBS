---
status: pending
tags: []
subject: Microbiology
topic: Introduction To Mycology
up: 236
---

### Immunological Methods for Fungal Detection

Immunological methods play a critical role in the rapid and accurate diagnosis of various fungal infections. These techniques primarily rely on detecting specific fungal antigens or the host's immune response ([[Antibody]] or delayed type hypersensitivity) against the invading pathogen. 

#### 1. Antigen Detection
Detecting circulating fungal antigens in patient samples (such as serum, urine, or [[cerebrospinal fluid]]) provides rapid diagnostic clues, especially in immunocompromised patients where antibody production may be unreliable. 

*   **Latex Agglutination Test**: Highly specific and sensitive (up to 95%) rapid test primarily used to detect the capsular antigen of *[[Cryptococcus neoformans]]* directly from cerebrospinal fluid (Organization Of Nervous System) or serum.
*   **[[Enzyme-Linked Immunosorbent Assay]] (ELISA)**: Used to identify specific structural components of the fungal cell wall shed into body fluids.
    *   **Galactomannan antigen**: Highly specific marker used for establishing the early diagnosis of invasive *[[Aspergillus]]* infections.
    *   **Beta-D-Glucan**: A pan-fungal marker used to diagnose invasive mycoses caused by *[[Candida Albicans|Candida]]*, *Aspergillus*, and *Pneumocystis*. 

**Table: Key Fungal Antigen Markers**

| Fungal Biomarker | Target Pathogen(s) | Primary Clinical Specimen |
| :--- | :--- | :--- |
| **Capsular antigen** | *Cryptococcus neoformans* | CSF, Serum |
| **Galactomannan antigen** | *Aspergillus* species | Serum, Urine |
| **Beta-D-Glucan** | *Candida*, *Aspergillus*, *[[HIV  AIDS\|Pneumocystis jirovecii]]* | Serum |

> [!warning] Diagram Alert
> Flowchart illustrating the steps of the latex agglutination test for cryptococcal antigen detection in CSF

#### 2. Antibody Detection
Detecting specific Antibody in the patient's serum can indicate current or past infection. This approach is most useful in immunocompetent hosts facing systemic mycoses.
*   **Methodologies Used**:
    *   Enzyme-Linked Immunosorbent Assay (ELISA)
    *   Immunodiffusion test (useful for *[[Histoplasmosis|Histoplasma]]* and *Coccidioides*)
    *   Agglutination test
    *   Complement fixation test (CFT)
*   **Clinical Limitation**: Antibody detection can yield false negatives in early stages of infection or in patients with profound [[immunosuppression]].

#### 3. Immunohistochemistry (IHC)
[[Immunohistochemistry]] is a tissue-based diagnostic method utilized when routine histopathological staining is inconclusive.
*   **Mechanism**: Employs fluorescent tagged antibodies that bind specifically to fungal antigens (e.g., cell surface [[Protein|proteins]]) on a tissue section.
*   **Clinical Application**: Extremely valuable for confirming the exact etiology of deep mycoses from biopsy samples.

#### 4. Skin Tests (Delayed Hypersensitivity)
Skin tests evaluate the host's [[Cell Mediated Immunity]] by demonstrating delayed type hypersensitivity (Type IV reaction) to specific fungal antigens. While they cannot differentiate between active disease and past exposure, they are highly useful in epidemiological studies.

Pathogens for which skin tests are available include:
*   *Histoplasma* (uses histoplasmin antigen)
*   *Blastomyces*
*   *Coccidioides*
*   *Paracoccidioides*
*   *Dermatophytes* (uses trichophytin antigen)
*   *Sporothrix*
*   *Candida*

> **Mnemonic for Fungi with Available Skin Tests:**
> **H**appy **B**ears **C**an **P**lay **D**uring **S**ummer **C**amp
> *   **H** = *Histoplasma*
> *   **B** = *Blastomyces*
> *   **C** = *Coccidioides*
> *   **P** = *Paracoccidioides*
> *   **D** = *Dermatophyte*
> *   **S** = *Sporothrix*
> *   **C** = *Candida*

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
