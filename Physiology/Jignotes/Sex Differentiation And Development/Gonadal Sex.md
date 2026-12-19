---
status: pending
tags: []
subject: Physiology
topic: Sex Differentiation And Development
up: 982
---

# Gonadal Sex

### Gonadal Sex Determination

Gonadal sex refers to the differentiation of the primitive gonads (bipotential primordia) into either testes in males or [[ovaries]] in females. This process occurs in utero and is strictly determined by the genetic sex (chromosomal complement) of the developing embryo.

> [!warning] Diagram Alert
> flowchart showing the differentiation of bipotential primordia into either testes under the influence of the SRY gene or ovaries in its absence

#### Mechanism of Male Gonadal Differentiation
The development of male gonads is an active process that requires specific genetic signaling to divert the primitive gonads from the default female pathway.

*   **Role of the Y Chromosome:** The Y chromosome is necessary and sufficient for the production of testes.
*   **The SRY Gene:** Located near the tip of the short arm of the Y chromosome is the [[SRY gene]] (Sex-determining Region of the Y chromosome).
*   **Gene Products:** The SRY gene codes for the testis-determining factor (TDF), which acts as a DNA-binding regulatory protein and transcription factor.
*   **Cascade Activation:** This transcription factor initiates a cascade of genes required for testicular differentiation, ultimately leading to the expression of the H-Y antigen and the formation of testes.
*   **Cellular Differentiation:** The newly formed testes will harbor [[Sertoli cells]] (which will secrete müllerian-inhibiting substance or MIS) and [[Leydig cells]] (which will secrete [[testosterone]]).

#### Mechanism of Female Gonadal Differentiation
The development of female gonads occurs as the "default" pathway in the absence of male-specific genetic triggers.

*   **Absence of Key Genes:** In a genetic female (XX pattern), the Y chromosome is absent, meaning the SRY gene is also absent.
*   **Lack of Trigger Proteins:** Without the SRY gene, neither the testis-determining factor (TDF) nor the H-Y antigen develop.
*   **Default Differentiation:** In the absence of these factors, the bipotential primordia naturally differentiate into ovaries.
*   **Requirement for X Chromosomes:** Although initial ovarian development is the default pathway, the presence of two intact X chromosomes is required for the full and normal maturation and maintenance of the ovaries.

#### Comparison of Gonadal Sex Differentiation

| Feature | Male Gonadal Development | Female Gonadal Development |
| :--- | :--- | :--- |
| **Genetic Requirement** | Presence of Y chromosome | Absence of Y chromosome (Requires two X chromosomes) |
| **Key Gene** | SRY gene | Absent |
| **Proteins Expressed** | Testis-determining factor (TDF), H-Y antigen | None of the male specific factors |
| **Resulting Gonad** | Testes | Ovaries |

#### Abnormalities of Gonadal Sex (Gonadal Dysgenesis)
Defects during [[meiosis]] (such as [[Mechanisms and structures of chromosomal anomalies#Nondisjunction|nondisjunction]]) or early mitotic divisions can lead to chromosomal abnormalities that directly impair the development of gonadal sex.

1.  **[[Turner Syndrome]] (45, XO):** 
    *   Caused by the absence of one [[Abnormal sex chromosome Constitutions|X chromosome]].
    *   Results in gonadal dysgenesis (also known as ovarian agenesis).
    *   The gonads are rudimentary or completely absent. Because there are no testes, female external genitalia develop, but no sexual maturation occurs at puberty due to the lack of functional ovaries.
2.  **[[Klinefelter Syndrome]] (47, XXY):**
    *   Caused by the presence of an extra X chromosome in a genetic male.
    *   Leads to seminiferous tubule dysgenesis.
    *   Patients have small testes and present with primary hypogonadism and infertility.
3.  **True Hermaphroditism:**
    *   A rare condition where an individual possesses both ovaries and testes.
    *   This is typically due to early mitotic errors resulting in [[mosaicism]], most commonly an XX/XY mosaicism pattern where different populations of cells have different chromosome complements.

> **Mnemonic:** 
> To remember the male genetic trigger: **S**ex **R**eally depends on **Y** (**SRY** gene on the **Y chromosome** creates the **testes**).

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
