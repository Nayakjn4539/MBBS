---
status: pending
tags: []
subject: Pediatrics
topic: Inborn Errors Of Immunity
up: 475
---

# X-linked Agammaglobulinemia

### Etiology and Genetics
*   **Inheritance Pattern:** X-linked recessive disorder, primarily affecting males.
*   **Genetic Defect:** Caused by a mutation in the gene encoding for Bruton tyrosine kinase (BTK). 
*   **Pathogenesis:** The BTK enzyme is essential for normal B cell maturation. Its deficiency leads to an arrest in B cell development, resulting in a profound lack of mature circulating B cells and a subsequent failure to produce [[immunoglobulins]].

### Pathophysiology
*   **Humoral Immunity Defect:** The absence of mature [[B lymphocytes]] (CD19+ cells) results in severe hypogammaglobulinemia or agammaglobulinemia (markedly reduced or absent IgG, IgA, IgM, and IgE).
*   **Cell-Mediated Immunity:** T cell function and absolute T cell counts (CD3+ cells) remain completely normal. 
*   **Maternal Protection:** Infants are initially asymptomatic at birth because they are protected by transplacentally acquired passive maternal antibodies (maternal IgG). 

> [!warning] Diagram Alert
> flowchart illustrating the arrest of b cell maturation in the bone marrow due to the btk gene mutation resulting in absent plasma cells and lack of immunoglobulin production

### Clinical Presentation
*   **Age of Onset:** Symptoms typically begin between **6 and 18 months of age** (the second half of infancy), coinciding with the catabolism and depletion of protective maternal IgG.
*   **Recurrent Infections:**
    *   **Respiratory Tract:** Recurrent sinopulmonary infections including [[pneumonia]], purulent rhinitis, [[chronic sinusitis]], and [[otitis media]]. 
    *   **Causative Organisms:** High susceptibility to encapsulated bacteria (e.g., *Streptococcus pneumoniae*, *[[Haemophilus influenzae]]*) and *[[Mycoplasma Pneumoniae|Mycoplasma]]*.
    *   **Gastrointestinal Tract:** Recurrent [[Epidemiology & control of acute diarrheal disease|diarrhea]], notably caused by *[[Giardia lamblia]]* and enteroviral infections.
    *   **Viral Handling:** Because T cell function is normal, these children can handle typical childhood viral exanthemata (e.g., [[HSV Infection|varicella]]/chickenpox) normally.
*   **Other Manifestations:** [[Failure to thrive]] and occasional [[arthritis]] can be observed.

### Physical Examination Findings
*   **Lymphoid Tissue:** Characteristically, physical examination reveals atrophic, hypoplastic, or completely absent tonsils and [[lymph nodes]] due to the lack of B cell follicles and germinal centers.

### Diagnostic Investigations
Diagnosis is established through a combination of quantitative immune profiling and genetic confirmation.

| Investigation | Expected Findings in XLA |
| :--- | :--- |
| **Serum Immunoglobulins** | Markedly reduced levels of all classes: [[IgG]], [[IgA]], [[IgM]], and [[IgE]]. |
| **Lymphocyte Subsets (Flow Cytometry)** | Profoundly decreased or absent [[B cells]] (CD19+ or CD20+ < 1-2%). Normal numbers of [[T cells]] (CD3+, CD4+, CD8+) and [[Natural Killer cells]] (CD16+/CD56+). |
| **Specific Antibody Responses** | Absent or very poor response to protein antigens (e.g., tetanus toxoid) and polysaccharide antigens (e.g., [[pneumococcal vaccine]]). Absent blood group isohemagglutinins. |
| **Protein Expression** | Absent or significantly reduced Bruton tyrosine kinase protein expression in monocytes/platelets on flow cytometry. |
| **Molecular/Genetic Testing** | Confirmation via DNA analysis/genetic sequencing revealing a mutation in the BTK gene. |

### Management 
The cornerstone of therapy is lifelong replacement of antibodies and aggressive management of infections.

1.  **Immunoglobulin Replacement Therapy**:
    *   Can be administered as Intravenous immunoglobulin (IVIg) every 3 to 4 weeks or Subcutaneous immunoglobulin (SCIg) every week.
    *   SCIg provides more stable trough IgG levels and is increasingly preferred.
    *   *Goal:* To maintain adequate trough levels of IgG to prevent severe infections and chronic complications.
2.  **Antimicrobial Therapy**:
    *   Prompt and aggressive use of antibiotics for any suspected bacterial infections.
    *   Continuous prophylactic antibiotics may be considered in patients with frequent breakthrough infections despite adequate IVIg/SCIg.
3.  **Avoidance of Live Vaccines**:
    *   [[Live attenuated vaccines]] (e.g., OPV, MMR, Rotavirus) are generally contraindicated in patients with severe antibody deficiencies to prevent vaccine-strain disease.

### Prognosis and Complications
*   With adequate and early immunoglobulin replacement therapy, the prognosis is generally good, and patients can reach adulthood and lead relatively normal lives.
*   **Long-term Complications:** Despite replacement therapy, patients remain at risk for chronic lung disease (such as [[bronchiectasis]]), chronic sinusitis, and [[conjunctivitis]], particularly if adequate trough levels of IgG are not consistently maintained.

### Mnemonic for X-linked Agammaglobulinemia
**BRUTON**
*   **B**oys primarily affected (X-linked recessive)
*   **R**ecurrent respiratory and GI infections (encapsulated bacteria, enterovirus, Giardia)
*   **U**nderdeveloped lymphoid tissue (absent tonsils and lymph nodes)
*   **T**yrosine kinase mutation (BTK gene)
*   **O**psonization defect due to panhypogammaglobulinemia
*   **N**ormal T-cells (CD3+), but Null B-cells (CD19+)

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
