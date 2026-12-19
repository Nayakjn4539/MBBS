---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 351
---

# Qualitative assays

### Qualitative Assays in Immunology

A **Qualitative Assay** is a type of Immunoassay designed specifically to determine the presence or absence of a target [[Antigen]] or [[Antibody]] in a Clinical specimen, rather than measuring its exact concentration. 

#### Core Principles
*   **Procedure:** The undiluted Specimen (e.g., patient Serum) is directly mixed with a known suspension of the corresponding Antigen or Antibody.
*   **Result Interpretation:** The outcome is strictly binary—reported as either **"Positive"** or **"Negative"**. 
*   **Limitation on Concentration:** It cannot determine the exact amount, volume, or Antibody titer present in the sample.

#### Major Limitations and False-Negative Results
The primary problem with a Qualitative Assay is its susceptibility to reporting a False-negative result. 
*   **Disproportionate Ratios:** For a visible Antigen-antibody reaction to take place, the molecules must be present in optimal proportions. If either the Antigen or the Antibody is present in an excessively higher quantity, the reaction fails to form a visible complex.
*   **[[Marrack's Lattice hypothesis]]:** This principle explains that visible precipitation or agglutination requires a lattice network. Extreme Antibody excess (Prozone) or Antigen excess (Postzone) prevents cross-linking and lattice formation, making the test appear negative even when the target is present.
*   **Solution:** To rule out a False-negative result caused by this disproportion, a **Quantitative test** should be performed using a series of diluted Serum samples.

> [!warning] Diagram Alert
> Line graph demonstrating Marrack's Lattice hypothesis, showing the bell curve of visible antigen-antibody complexes peaking at the zone of equivalence, and dipping at the zones of antibody excess and antigen excess

#### Qualitative vs. Quantitative Assays

| Feature | Qualitative Assays | [[Quantitative Assays]] |
| :--- | :--- | :--- |
| **Primary Goal** | Detects presence or absence (Yes/No) | Measures exact amount or Antibody titer |
| **Specimen Preparation** | Undiluted Clinical specimen | Serial dilutions of Serum |
| **Result Output** | Positive or Negative | Highest dilution showing an observable reaction (Titer) |
| **Risk of Disproportion Error** | High risk of False-negative result | Low risk (ruled out by dilution series) |
| **Reliability** | Used for rapid screening | Highly reliable, differentiates true negative from false-negative |

> **Mnemonic for Assays:**
> *   **QUAL**itative = **QUAL**ity of the sample (Is the pathogen/antibody there? Yes/No).
> *   **QUANT**itative = **QUANT**ity of the sample (How much is there? Yields a number/titer).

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
