---
status: pending
tags: []
subject: Pathology
topic: Diseases Of The Immune System
up: 179
---

# Hyper-IgM syndrome

### Pathogenesis and Genetics

Hyper-IgM syndrome is a primary immunodeficiency disorder characterized by a failure of [[B cells]] to undergo immunoglobulin class switching (isotype switching). 

Under normal physiological conditions, immunoglobulin class switching requires two key signals during B-cell activation:
1. The first signal is antigen presentation.
2. The second signal involves the binding of CD40L (expressed on [[helper T cells]] or Th-cells) to the CD40 receptor (expressed on the surface of B cells). 

This interaction, along with the secretion of cytokines like [[Interleukins|IL-4]] and IL-5, induces the B cells to switch their antibody production from [[IgM]] and [[IgD]] to other isotypes like [[IgA]], [[IgG]], and [[IgE]].

In Hyper-IgM syndrome, this crucial second signal is defective due to genetic mutations. The condition arises from:
*   **Mutated CD40L:** This defect occurs on the helper T cells. It is an **X-linked recessive** disorder and is the most common form.
*   **Mutated CD40 receptor:** This defect occurs directly on the B cells.

Because the second signal cannot be delivered to the helper T cells, the essential cytokines required for immunoglobulin class switching are never produced. 

> [!warning] Diagram Alert
> Flowchart demonstrating the interaction between a Helper T cell (showing CD40L) and a B cell (showing CD40 receptor) and how a block at this junction prevents the transition from IgM to IgG, IgA, and IgE.

### Immunological Profile

The inability to undergo isotype switching results in a very specific pattern of immunoglobulins in the serum, alongside specific cellular findings:

| Immunological Parameter | Finding in Hyper-IgM Syndrome | Pathological Rationale |
| :--- | :--- | :--- |
| **IgM** | Elevated | B cells continuously produce IgM but cannot switch to other classes. |
| **IgG, IgA, IgE** | Markedly Decreased / Absent | Failure of immunoglobulin class switching. |
| **Mature [[B Lymphocytes\|B-cells]]** | Normal | The maturation of B cells themselves is not impaired; normal mature B-cells are seen in the periphery. |
| **Germinal centers** | Normal or Hyperplastic | Due to the presence and accumulation of normal mature B-cells that cannot properly differentiate into varied plasma cells. |

### Clinical Manifestations

The clinical presentation is directly tied to the specific classes of immunoglobulins that the patient is missing:
*   **Recurrent pyogenic infections:** The lack of IgG leads to poor opsonization of bacteria, making the patient highly susceptible to pyogenic (pus-forming) organisms. 
*   **Mucosal infections:** The lack of IgA severely impairs [[B Cells#Mucosal Immunity|mucosal immunity]], leading to recurrent infections at mucosal sites (such as the sinopulmonary and gastrointestinal tracts).
*   **Opportunistic Infections:** Patients have a notably increased susceptibility to specific pathogens, particularly severe infections with *Pneumocystis carinii*.

> **Mnemonic for Hyper-IgM Syndrome:**
> **"M"** for **M**uch **M**acroglobulin (IgM).
> **"M"** for **M**issing IgG, IgA, IgE.
> **"M"** for **M**utated CD40L (most common) or CD40.
> **"M"** for **M**ucosal infections (due to lack of IgA) and **M**icrobes like *Pneumocystis*.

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
