---
status: pending
tags: []
subject: Biochemistry
topic: Nucleotides Chemistry And Metabolism
up: 715
---

# Adenosine Deaminase Deficiency

### Adenosine Deaminase (ADA) Deficiency

Adenosine deaminase deficiency is a rare, autosomal recessive disorder of purine metabolism that primarily affects the immune system. It is one of the leading metabolic causes of [[severe combined immunodeficiency]] (SCID), leading to the profound depletion and dysfunction of both [[T Cells\|T-cells]] and [[B Lymphocytes|B-cells]].

#### Biochemical Defect
*   **Deficient Enzyme:** [[Adenosine Deaminase Deficiency|Adenosine deaminase]] (ADA)
*   **Normal Function:** ADA is a cytosolic enzyme involved in the purine salvage pathway and purine degradation. It normally catalyzes the deamination of [[adenosine]] to inosine and deoxyadenosine to deoxyinosine.
*   **Metabolic Consequence:** A deficiency leads to the massive accumulation of its substrates, adenosine and deoxyadenosine, which are subsequently phosphorylated into their nucleotide forms, leading to highly elevated intracellular levels of dATP and [[adenosine triphosphate]] (ATP).

#### Pathogenesis of Immunodeficiency
Lymphocytes possess exceptionally high levels of adenosine deaminase activity and rely heavily on this pathway. The accumulation of metabolites creates a highly toxic environment for immune cells through several mechanisms:

1.  **Inhibition of DNA Synthesis:**
    *   High levels of intracellular dATP allosterically inhibit ribonucleotide reductase, the key enzyme required for converting ribonucleotides into deoxyribonucleotides.
    *   This inhibition starves the cell of other DNA precursors (especially dCTP), profoundly suppressing [[DNA Replication|DNA synthesis]] and preventing lymphocyte proliferation.
2.  **Impaired Methylation Reactions:**
    *   Accumulating deoxyadenosine inactivates S-adenosyl homocysteine hydrolase.
    *   This leads to an accumulation of S-adenosylhomocysteine, which inhibits the production of [[S-adenosylmethionine]] (SAM).
    *   Decreased SAM impairs critical methylation reactions necessary for RNA processing and DNA regulation.
3.  **Elevation of cAMP:**
    *   Increased cellular adenosine can stimulate cell surface receptors, leading to inappropriately high levels of [[cyclic AMP]] (cAMP), which further disrupts immune cell signaling and activation.

> [!warning] Diagram Alert
> flowchart showing pathogenesis of adenosine deaminase deficiency from substrate accumulation to immune cell death

#### Clinical Manifestations
*   **Onset:** Typically presents in infancy. If untreated, it is usually fatal within the first 2 years of life.
*   **Infections:** Recurrent, overwhelming, and life-threatening [[AIDS#Opportunistic Infections|opportunistic infections]] (bacterial, viral, fungal, and protozoal).
*   **Failure to thrive:** Severe growth retardation and weight loss.
*   **Systemic features:** Patients may occasionally present with [[Chronic Liver Disease|liver disease]] or neurological abnormalities.

#### Laboratory Findings and Diagnosis

| Diagnostic Marker | Expected Finding | Pathophysiological Reason |
| :--- | :--- | :--- |
| **Lymphocyte count** | Markedly decreased (lymphocytopenia) | Apoptosis and arrested development of T-cells, B-cells, and [[natural killer cells]] |
| **Intracellular dATP** | Severely elevated | Phosphorylation of un-metabolized deoxyadenosine by cellular kinases |
| **Serum/Urine [[Uric Acid Synthesis Inhibitors\|uric acid]]** | Decreased (hypouricemia) | Defective breakdown of purine nucleotides stops the pathway from reaching the end product |
| **[[Immunoglobulins]]** | Decreased | Poor B-cell function and lack of T-cell help |

*Note: In an unrelated diagnostic context, the estimation of CSF ADA level is a widely used clinical biomarker for the diagnosis of [[tuberculous meningitis]].*

#### Treatment and Management
Since [[lymphocytes]] cannot survive the toxic accumulation of metabolites, immediate and sustained interventions are required:

*   **Enzyme Replacement Therapy (ERT):** Weekly intramuscular injections of PEG-ADA (polyethylene glycol-modified bovine adenosine deaminase). The PEGylation extends the half-life of the enzyme and reduces immunogenicity, clearing the toxic metabolites from the plasma.
*   **[[Haematopoetic Stem cell transplantation|Bone Marrow Transplantation]] (BMT):** Transfer of hematopoietic stem cells from an HLA-matched donor. This provides a permanent supply of healthy lymphocytes that express functional ADA.
*   **[[Gene therapy and application of genetics in medicine|Gene Therapy]]:** ADA deficiency holds historical significance as the *first* human disease to be successfully treated with gene replacement therapy (in 1990). The patient's own T-cells or [[Haematopoetic Stem cell transplantation\|stem cells]] are harvested, transduced with a normal ADA gene using a viral vector, and infused back into the body.
*   **Supportive Care:** Prophylactic antibiotics, antivirals, and regular intravenous immunoglobulin infusions to prevent devastating infections.

> **Mnemonic:** To remember the key features of ADA Deficiency, think of **ADA**:
> **A**ccumulates dATP
> **D**ecreases DNA synthesis
> **A**bsent immunity (severe combined immunodeficiency)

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
