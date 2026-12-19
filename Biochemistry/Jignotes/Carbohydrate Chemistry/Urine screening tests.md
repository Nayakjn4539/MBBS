---
status: pending
tags: []
subject: Biochemistry
topic: Carbohydrate Chemistry
up: 184
---
# Urine screening tests

### Urine Screening Tests for Mucopolysaccharidoses

In healthy individuals, [[glycosaminoglycans]] (GAGs) or [[mucopolysaccharides]] are degraded within the lysosomes. However, in a group of [[lysosomal storage disorders]] known as [[mucopolysaccharidoses]] (MPS), specific [[Lysosomes#Lysosomal Enzymes|lysosomal enzymes]] are deficient. This leads to the abnormal accumulation of these complex carbohydrates in tissues and their subsequent excessive excretion in urine. 

Simple **urine screening tests** are the first-line biochemical investigations used to detect the presence of these excreted glycosaminoglycans before proceeding to more specific, confirmatory enzyme assays or genetic testing.

---

### 1. Cetavlon Test (Cetyl Trimethyl Ammonium Bromide Test)
This is a simple, highly effective precipitation test used primarily for the screening of Hurler's syndrome (also historically known as gargoylism).

*   **Reagent Composition:** 5% cetyl trimethyl ammonium bromide (Cetavlon) prepared in a 1M citrate buffer at a pH of 6.0.
*   **Procedure:** 
    1. Take 5 mL of fresh urine sample from the suspected patient.
    2. Add 1.0 mL of the Cetavlon reagent to the urine.
    3. Mix well and allow the solution to stand at room temperature for 30 minutes.
*   **Observation & Interpretation:** The formation of a **thick, heavy white precipitate** indicates a positive result, confirming the abnormal presence of mucopolysaccharides in the urine. 

### 2. CPC Test (Cetyl Pyridinium Chloride-Citrate Turbidity Test)
The CPC test is another turbidity-based screening method used to detect the excessive urinary excretion of GAGs.

*   **Clinical Utility:** Primarily utilized as a screening tool for Hurler's syndrome and Hunter's disease.
*   **Sensitivity:** It is generally considered **less sensitive** than the Cetavlon test. It measures the turbidity created when cetyl pyridinium chloride interacts with the negatively charged sulfate and carboxyl groups of the excreted glycosaminoglycans.

### 3. Alcian Blue Staining and Advanced Chromatography
While turbidity tests provide a basic "positive or negative" screening for overall GAG excretion, they cannot differentiate between the specific types of accumulated GAGs (such as [[dermatan sulfate]], heparan sulfate, or [[keratan sulfate]]).

*   **Methodology:** Alcian blue staining is used in conjunction with 2D gel electrophoresis or 2D gel chromatography. 
*   **Clinical Utility:** These techniques separate and identify the exact types of mucopolysaccharides present in the urine. This is crucial for differentiating between the various classes of mucopolysaccharidoses (e.g., distinguishing Sanfilippo syndrome from Morquio syndrome).

---

### Summary of Urine Screening Tests

| Screening Test | Primary Reagent | Characteristics & Clinical Utility |
| :--- | :--- | :--- |
| **Cetavlon Test** | 5% cetyl trimethyl ammonium bromide | Produces a heavy white precipitate; highly indicative of Hurler's syndrome. |
| **CPC Test** | Cetyl pyridinium chloride | Turbidity test for Hurler's syndrome and Hunter's disease; less sensitive than Cetavlon. |
| **Alcian Blue Staining** | Alcian blue dye | Used with 2D gel electrophoresis to specifically identify and differentiate various mucopolysaccharidoses. |

> [!warning] Diagram Alert
> flowchart showing the stepwise approach to urine screening for mucopolysaccharidoses using cetavlon, cpc, and alcian blue tests followed by confirmatory testing

---

### Memory Aid
**Mnemonic to remember the screening approach for Mucopolysaccharidoses:**
**"C-C-A Catch The GAGs!"**
*   **C** = **C**etavlon Test (Heavy white precipitate)
*   **C** = **C**PC Test (Turbidity, less sensitive)
*   **A** = **A**lcian Blue (Used with electrophoresis for specific identification)
*   **Catch The GAGs** = Identifies **G**lycos**A**mino**G**lycans in urine.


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
