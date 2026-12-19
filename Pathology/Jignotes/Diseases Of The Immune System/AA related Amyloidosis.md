---
status: pending
tags: []
subject: Pathology
topic: Diseases Of The Immune System
up: 200
Date: 2026-09-18
Time: 19:11
video link:
---

# AA related Amyloidosis

### Overview of AA-Related Amyloidosis

AA-related amyloidosis, also historically referred to as [[Reactive Systemic Amyloidosis]] or secondary amyloidosis, is a systemic disease characterized by the extracellular deposition of pathological, misfolded fibrillar proteins in various organs. The deposits encroach upon normal parenchymal structures, leading to progressive tissue damage and organ dysfunction. 

### Biochemical Composition

*   **Fibril Protein:** The deposits consist of the AA fibril protein, an 8.5-kD molecule without sequence homology to immunoglobulins.
*   **Precursor Protein:** The AA protein is derived from the partial proteolytic cleavage of a larger 12.5-kD serum precursor called Serum amyloid-associated protein (SAA).
*   **Carrier State:** In the plasma, SAA normally circulates bound to high-density lipoprotein 3 (HDL3).

### Pathogenesis

The formation of AA amyloid deposits is fundamentally linked to prolonged inflammatory states.
1.  **Stimulus:** A state of [[chronic inflammation]] or tissue damage triggers immune cells, particularly activated [[macrophages]].
2.  **Cytokine Release:** These macrophages release key pro-inflammatory cytokines, specifically [[Cytokines|IL-6]] and IL-1.
3.  **Hepatic Synthesis:** The cytokines act on the liver to upregulate the synthesis of SAA, an acute-phase reactant protein.
4.  **Defective Degradation:** Under normal circumstances, SAA is degraded by macrophage-derived enzymes. In amyloidosis, there is defective or incomplete proteolytic degradation of this precursor.
5.  **Fibrillogenesis:** The incompletely degraded protein misfolds and aggregates into insoluble, cross-beta-pleated sheets, forming amyloid fibrils that deposit in the extracellular space.

> [!warning] Diagram Alert
> Pathogenesis of AA Amyloidosis showing chronic inflammation stimulating macrophages to release IL-1 and IL-6, which act on the liver to produce SAA, ultimately leading to defective proteolysis and deposition of AA amyloid fibrils in tissues

### Associated Conditions

AA amyloidosis is "secondary" because it arises as a complication of an underlying chronic inflammatory or neoplastic process.

**Mnemonic to remember causes of AA Amyloidosis:** **CANS**
*   **C**hronic infections
*   **A**utoimmune diseases
*   **N**eoplasms
*   **S**kin-popping (Intravenous drug use)

| Category | Specific Diseases | Clinical Notes |
| :--- | :--- | :--- |
| **Autoimmune/Connective Tissue Diseases** |[[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]]], [[Ankylosing spondylitis]], [[Inflammatory bowel disease]] ([[Crohn disease]], [[ulcerative colitis]]) | Currently the most common causes; Rheumatoid arthritis is the most frequently associated condition overall (~3% of RA patients develop it). |
| **Chronic Infections** | [[Tuberculosis]], [[Bronchiectasis]], [[Chronic osteomyelitis]] | Historically the most important causes; incidence has vastly diminished due to effective antibiotic therapy. |
| **Intravenous Drug Use** | Chronic skin infections from "skin-popping" | Commonly seen in heroin users who inject drugs subcutaneously. |
| **Neoplasms** | [[Renal cell carcinoma]], [[Hodgkin lymphoma]] | Seen in association with certain solid tumors and lymphomas. |
| **Heredofamilial Syndromes** | Familial Mediterranean fever | An autosomal recessive disorder presenting with recurrent fever and serosal inflammation, leading to AA deposits. |

### Morphology and Organ Involvement

Deposits of AA amyloid are systemic and typically affect the kidneys, liver, [[spleen]], [[lymph nodes]], adrenals, and [[thyroid gland]]. 

*   **Kidney (Renal Amyloidosis):** The kidney is the most commonly and severely affected organ. It classically presents clinically as[[General Medicine/Jignotes/Renal/Nephrotic Syndrome]]]. Deposits cause progressive obliteration of the glomerular architecture.
*   **Liver (Hepatic Amyloidosis):** Deposits initially appear in the space of Disse and progressively compress the adjacent [[Bilirubin Metabolism|hepatocytes]] and hepatic sinusoids. This leads to pressure atrophy of the liver parenchyma and manifests as moderate to marked [[Chronic Liver Disease|hepatomegaly]] (though liver function is usually preserved).
*   **Spleen (Splenic Amyloidosis):** Leads to severe splenomegaly with two distinct gross patterns:
    *   *Sago spleen:* Amyloid deposits predominantly in the white pulp (splenic follicles).
    *   *Lardaceous spleen:* Amyloid deposits in the red pulp (splenic sinuses) forming large map-like areas.

### Laboratory Diagnosis and Staining

Diagnosis relies heavily on the histologic demonstration of amyloid in appropriate tissue biopsies, commonly from the [[kidney]], rectum, or an abdominal fat pad aspirate.

*   **Light Microscopy (H&E):** Amyloid appears as an amorphous, eosinophilic, structureless, hyaline material in the extracellular space.
*   **Congo Red Stain:** The definitive stain for all types of amyloid. Imparts a pink-red color to the deposits under ordinary light.
*   **Polarizing Microscopy:** When the Congo red-stained tissue is viewed under polarized light, the cross-beta-pleated sheet configuration of the fibrils produces a pathognomonic apple-green birefringence.
*   **Potassium Permanganate Test:** This test specifically distinguishes **AA amyloid** from **AL amyloid**. 
    *   When the tissue section is pre-treated with potassium permanganate or [[trypsin]] before applying Congo red, **AA amyloid** loses its affinity for the dye (turns negative/loses congophilia). 
    *   Primary AL amyloid retains its congophilia after this treatment.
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
