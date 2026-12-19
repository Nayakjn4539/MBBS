---
status: pending
tags: []
subject: Biochemistry
topic: Amino Acids And Proteins
up: 69
---

### Quantitative Estimation of Proteins

#### 1. Kjeldahl's Procedure
The Kjeldahl's method is a classic, gold-standard technique for the quantitative estimation of total protein nitrogen in a sample.

**Steps in Kjeldahl's Procedure:**
1. **Digestion:** The protein sample is digested by boiling at 360°C with concentrated sulfuric acid. This reaction utilizes copper sulfate and sodium sulfate as catalysts.
2. **Reduction:** The nitrogen present in the protein is reduced to [[ammonia]], which is immediately absorbed by the acidic medium to form ammonium sulfate.
3. **Alkalinization & Liberation:** After cooling, the digest is made alkaline by adding excess alkali. This step liberates free ammonia gas ($NH_3$).
4. **Absorption & Back-Titration:** The liberated ammonia is absorbed by a known, measured quantity of standard acid kept in a separate vessel. The excess, unreacted acid is then back-titrated with a standard base. The amount of liberated ammonia, and subsequently the protein nitrogen content, is calculated from this titration.

*Mnemonic to remember the steps of Kjeldahl's Procedure:* **DR. AB**
* **D**igestion
* **R**eduction
* **A**lkalinization
* **B**ack-titration

> [!warning] Diagram Alert
> Flowchart illustrating the sequential steps of Kjeldahl's Procedure from digestion with sulfuric acid to final back-titration

#### 2. Spectrophotometric and Colorimetric Methods
Quantitative estimation in standard laboratory settings often relies on the reaction of specific protein components with chemical reagents or their inherent light-absorbing properties.

| Method | Principle | Key Requirements & Notes |
| :--- | :--- | :--- |
| **Biuret Test** | Cupric ions ($Cu^{2+}$) in an alkaline medium form a violet/purple coordination complex with [[Peptide bond formation\|peptide bond]] nitrogen. | Requires a minimum of **two peptide bonds**. Individual [[amino acids]] and dipeptides will *not* yield a positive quantitative result. |
| **UV Spectroscopy** | Measures absorbance at 280 nm. Based on the property of aromatic amino acids (primarily [[tryptophan]], [[tyrosine]], and [[phenylalanine]]) to absorb ultraviolet light. | Direct and non-destructive. The absorbance is directly proportional to the aromatic amino acid content of the protein. |

#### 3. Clinical Quantification of Proteins (Urine and Plasma)
Accurate measurement of [[plasma proteins]] and urinary proteins is crucial for diagnosing conditions like [[General Medicine/Jignotes/Renal/Nephrotic Syndrome]], [[chronic kidney disease]], and [[multiple myeloma]].

* **Dipstick Test:** A rapid bedside or clinical laboratory method used to detect and roughly quantify [[proteinuria]]. The standard detection limit for a standard dipstick is 200–300 mg/L.
* **Early Morning Urine (EMU) Analysis:** An overnight first-voided sample is preferred for quantitative measurement to rule out benign orthostatic albuminuria.
* **Protein-Creatinine Ratio:** Calculated from urine samples to determine if a patient has nephrotic-range proteinuria (>3.5) and to predict the progression of chronic kidney disease.
* **Immunochemical Techniques:** Highly sensitive assays such as radial immunodiffusion and immunoturbidimetry are utilized specifically to detect and quantify microalbuminuria (very small amounts of albumin in urine that standard dipsticks might miss).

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
