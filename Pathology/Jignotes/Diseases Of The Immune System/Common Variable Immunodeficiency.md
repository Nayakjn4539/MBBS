---
status: pending
tags: []
subject: Pathology
topic: Diseases Of The Immune System
up: 180
---

# Common Variable Immunodeficiency

### Common Variable Immunodeficiency (CVID)

**Definition**
Common variable immunodeficiency (CVID) is a [[primary immunodeficiency disease]] characterized by hypogammaglobulinemia and impaired [[humoral immunity]]. It is largely considered a diagnosis of exclusion and is pathogenetically rooted in the failure of mature [[B lymphocytes]] to differentiate into antibody-producing plasma cells.

**Aetiopathogenesis and Molecular Genetics**
The exact genetic basis is heterogeneous, but specific genetic mutations have been identified that lead to maturation arrest:
*   **BAFF gene mutation:** Leads to an intrinsic B-cell defect.
*   **ICOS gene mutation:** Leads to an intrinsic T-cell defect, which secondarily impairs the necessary T-cell help required for B-cell maturation.
*   **Mechanism:** These genetic defects prevent the normal conversion and maturation of mature B-cells into plasma cells. 
*   **Consequence:** There is a marked decrease in the production of all classes of [[immunoglobulins]] (Ig), leading to a severely blunted humoral immune response.

> [!warning] Diagram Alert
> Flowchart showing the differentiation pathway of B-cells, highlighting the specific maturation block from mature B-cell to plasma cell caused by BAFF and ICOS gene defects

**Clinical Features**
The clinical manifestations of CVID are directly caused by the profound antibody deficiency:
*   **Age and Sex Distribution:** Unlike [[X-linked agammaglobulinemia]] (which appears early in male infants), CVID affects both sexes equally. The onset of symptoms is characteristically later, typically presenting in childhood or adolescence.
*   **Bacterial Infections:** Patients classically present with recurrent sinopulmonary pyogenic infections.
*   **Viral Infections:** Approximately 20% of patients experience recurrent herpesvirus infections. There is also a distinct susceptibility to serious enterovirus infections, which can lead to life-threatening [[Acute Bacterial Meningitis|meningoencephalitis]].
*   **Gastrointestinal Involvement:** Individuals with this disorder are highly prone to developing persistent diarrhea, classically caused by the intestinal parasite [[Giardia lamblia]].

**Morphology and Histopathology**
Despite the lack of antibody production, the patient's lymphoid tissues are not depleted of immune cells.
*   **Hyperplastic Tissues:** The [[lymph nodes]], [[spleen]], and gut-associated lymphoid tissue characteristically show hyperplastic germinal centers.
*   **Pathologic Basis:** This hyperplasia occurs because the [[B cells]] are present and fully capable of proliferating in response to antigenic stimulation. However, because they are defective in their ability to undergo further maturation into plasma cells, they accumulate within the germinal centers.

**Comparison: CVID vs. X-Linked Agammaglobulinemia (Bruton's Disease)**

| Feature | Common Variable Immunodeficiency | X-linked Agammaglobulinemia |
| :--- | :--- | :--- |
| **Age of Onset** | Childhood or adolescence | Infancy (usually after 6 months of age) |
| **Sex Predilection** | Both sexes equally affected | Exclusively males (X-linked recessive) |
| **Basic Defect** | Defective maturation of B-cells to plasma cells | Defective maturation of pro-B cells to pre-B cells (BTK gene mutation) |
| **Lymphoid Tissue** | Hyperplastic germinal centers | Absent or markedly reduced germinal centers |

**Mnemonic for CVID Clinical Profile:**
**CVID**
*   **C**hildhood/Adolescent onset (Later onset than XLA)
*   **V**iral (Herpes, Enterovirus) and Parasitic (*Giardia*) infections 
*   **I**mmunoglobulins are severely decreased (Hypogammaglobulinemia)
*   **D**efective maturation to plasma cells (leaving hyperplastic germinal centers)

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
