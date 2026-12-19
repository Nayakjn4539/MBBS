---
status: pending
tags: []
subject: Pathology
topic: Diseases Of The Immune System
up: 177
---

# Bruton Agammaglobulinemia

### Bruton Agammaglobulinemia (X-Linked Agammaglobulinemia)

Bruton Agammaglobulinemia, widely known as [[X-linked Agammaglobulinemia]] (XLA), is a congenital primary immunodeficiency disorder characterized by a complete lack of circulating [[immunoglobulins]] due to a failure in B-cell maturation. 

> [!warning] Diagram Alert
> Flowchart showing normal B-cell maturation pathway and highlighting the exact block at the pre-B cell stage caused by BTK gene mutation

#### Genetics and Pathogenesis
*   **Inheritance Pattern:** The disease follows an X-linked recessive inheritance pattern, which means it almost exclusively affects boys (Boys > Girls).
*   **Gene Mutation:** It is caused by a mutation in the BTK gene which normally encodes for Bruton tyrosine kinase.
*   **Pathophysiology:** Bruton tyrosine kinase is an essential enzyme for the proper development of [[B lymphocytes]]. The mutation causes a complete block in differentiation, meaning that naive B cells cannot mature into antibody-secreting plasma cells.
*   **Immunological Consequence:** Because of the lack of functional plasma cells, the patient suffers from defective [[humoral immunity]].

#### Clinical Features
*   **Age of Onset:** Symptoms classically present *after 6 months of life*. During the first 6 months, the infant is protected by circulating maternal antibodies (IgG) acquired transplacentally. Once these degrade, the child becomes highly symptomatic.
*   **Recurrent Infections:** Due to the lack of opsonizing antibodies, patients are highly susceptible to specific pathogens:
    *   **Bacterial infections:** Particularly recurrent sinopulmonary infections caused by encapsulated bacteria.
    *   **Viral Infections:** Highly susceptible to enterovirus species, such as [[poliovirus]] and coxsackievirus.
    *   **Parasitic Infections:** Frequently suffer from gastrointestinal infections caused by [[Giardia lamblia]].

#### Laboratory and Histopathological Findings

| Parameter | Finding in Bruton Agammaglobulinemia |
| :--- | :--- |
| **B lymphocytes** | Markedly absent in the peripheral blood smear; tested via absence of markers like CD19, CD20, and CD21. |
| **Immunoglobulins** | Complete absence or extremely low levels of all classes (IgG, IgA, IgM, IgE). |
| **[[Lymph nodes]]** | Histology reveals absent germinal centers and lack of primary lymphoid follicles. |
| **[[T lymphocytes]]** | Cell-mediated immunity remains intact; T cell numbers and function are generally normal. |

#### 🧠 Mnemonic for Quick Recall
Remember the **"B"s of Bruton's**:
*   **B**ruton's Agammaglobulinemia
*   **B**oys predominantly affected (X-linked recessive)
*   **B**TK gene mutation (Bruton Tyrosine Kinase)
*   **B**-cell maturation defect (cannot form plasma cells)
*   **B**acterial infections (onset after 6 months)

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
