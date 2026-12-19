---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 359
---

# Enzyme Linked Fluorescent Assays

*Please note: The provided sources do not explicitly describe a specific test termed "Enzyme Linked Fluorescent Assay" (ELFA). However, they provide extensive foundational details on the two techniques that combine to form its basis: **[[Enzyme-Linked Immunosorbent Assay]] (ELISA)** and **[[Immunofluorescence assay]] (IFA)**. The following medical notes synthesize the concepts of enzyme-linked and fluorescent-labeled immunoassays based on the provided text.*

### Overview of Labeled Immunoassays
Modern immunodiagnostics heavily rely on newer techniques that use a detector molecule to label an [[Antibody]] or [[antigen]]. This label detects the corresponding target in a clinical sample by producing a visible effect. 

The core principle remains the same across these assays, but they differ by the type of labeled molecule used:
*   **Enzyme-Linked Immunosorbent Assay (ELISA):** Uses an [[Enzyme|enzyme]] that acts on a specific substrate to produce a color change.
*   **Immunofluorescence assay (IFA):** Uses a fluorescent dye that emits light when exposed to a specific wavelength.

> **Mnemonic for Labeled Immunoassays:**
> **E**very **F**luorescent **R**eaction **C**ounts
> **E** = ELISA (Enzyme)
> **F** = Immunofluorescence assay (Fluorescent dye)
> **R** = [[Radioimmunoassay]] (Radioactive isotope)
> **C** = Chemiluminescence-linked immunoassay (Chemiluminescent compound)

### 1. Immunofluorescence Assays (IFA)
[[Immunofluorescence]] refers to a process where fluorescent compounds (fluorochromes) absorb high energy-shorter wavelength ultraviolet light rays and in turn emit visible light rays with a low energy-longer wavelength. 

*   **Label:** The most commonly used fluorescent compound is **fluorescein isothiocyanate (FITC)**.
*   **Detection:** Visualized using a fluorescence microscope. 
*   **Target:** IFA detects antigens or an antigen-antibody complex directly on the cell surface (unlike ELISA, which detects free antigens/antibodies in fluids).

#### Types of Immunofluorescence Assays
1.  **Direct Immunofluorescence Assay (Direct IFA):**
    *   A sample containing cells with surface antigens is smeared on a slide.
    *   A primary antibody specific to the antigen, chemically labeled with a fluorochrome, is added.
    *   If the target antigen (e.g., *[[Gram Negative Bacilli infections#Legionella pneumophila|Legionella pneumophila]]* or *[[Rabies virus]]* antigens) is present, the fluorescent antibodies bind to it, causing it to fluoresce under ultraviolet light.
2.  **Indirect Immunofluorescence Assay (Indirect IFA):**
    *   Used primarily to detect antibodies in a patient's serum.
    *   Involves a two-antibody system. First, an unlabeled target antibody (from the patient's serum) binds to a known microbial antigen fixed on a slide.
    *   A secondary antibody (e.g., antihuman globulin) tagged with a fluorescent dye is then added.
    *   **Advantage:** This method intensifies fluorescence because multiple labeled secondary antibodies can bind to each unlabeled primary target antibody. Furthermore, a single fluorescent antihuman globulin conjugate can detect antibodies to *any* antigen, removing the need to prepare separate fluorescent antibodies for every pathogen.

### 2. Enzyme-Linked Immunosorbent Assay (ELISA)
The principle of ELISA is almost identical to that of immunofluorescence, with the key difference being the use of an enzyme instead of a fluorescent dye. 

*   **Enzymes Used:** Common enzymes include horseradish peroxidase and [[alkaline phosphatase]].
*   **Substrates:** The enzyme gives rise to a color change by acting on a specific substrate (e.g., tetramethyl benzidine for peroxidase, or p-nitrophenyl phosphate for alkaline phosphatase).
*   **Detection:** The intensity of the colored product is directly proportional to the amount of bound antigen/antibody and is measured using a spectrophotometer (ELISA reader).

#### Formats of ELISA
> **Mnemonic for ELISA types:** 
> Think of **DISC**: **D**irect, **I**ndirect, **S**andwich, **C**ompetitive.

1.  **Direct ELISA:** The solid phase (wells of microtiter plates) is precoated with the target antigen.
2.  **Indirect ELISA:** Wells are coated with antigen. Patient serum (containing primary antibody) is added. An enzyme-labeled secondary antibody (goat antihuman immunoglobulin) is then added to detect the bound primary antibody.
3.  **Sandwich ELISA:** Used for antigen detection. Wells are coated with a capture antibody. Patient sample containing the antigen is added, followed by a second enzyme-labeled antibody specific for a different epitope on the antigen. This sandwiches the antigen between two antibodies.
4.  **Competitive ELISA:** Detects either antigen or antibody based on the competition for binding sites. The intensity of the final color is *inversely proportional* to the amount of antigen present in the test serum.

> [!warning] Diagram Alert
> Flowchart illustrating the structural comparison between Indirect Immunofluorescence (using fluorescent dye) and Sandwich ELISA (using enzyme and substrate)

### 3. Comparison of IFA and ELISA

| Feature | Enzyme-Linked Immunosorbent Assay (ELISA) | Immunofluorescence assay (IFA) |
| :--- | :--- | :--- |
| **Labeling Agent** | Enzyme (e.g., Horseradish Peroxidase) | Fluorescent dye (e.g., Fluorescein isothiocyanate) |
| **Detection Method** | Color change measured by a spectrophotometer | Light emission viewed under a fluorescence microscope |
| **Primary Utility** | Detects free antigen or Antibody in fluid | Detects antigen or antigen-antibody complex on cell surfaces |

### 4. Advanced and Related Hybrid Assays
*   **ELISPOT test:** A specialized modification of ELISA used for the quantitative detection of specific cells (such as a plasma cell or macrophage) that are actively producing antibodies or [[Cytokines|cytokines]]. The released cytokines are bound by a capture antibody in the immediate vicinity of the secreting cell, producing an insoluble colored spot indicating the cell's location.
*   **[[Immunohistochemistry]]:** Combines principles of IFA and ELISA to detect antigens in cells of a tissue section. The antibody directed against the tissue antigen can be conjugated to either a fluorescent dye or an enzyme (like peroxidase) that catalyzes a color-producing reaction.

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
