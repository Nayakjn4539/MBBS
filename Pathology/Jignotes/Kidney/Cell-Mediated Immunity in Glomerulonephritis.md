---
status: pending
tags: []
subject: Pathology
topic: Kidney
up: 677
---

# Cell-Mediated Immunity in Glomerulonephritis

### Overview of Immune Mechanisms in Glomerular Disease

While the vast majority of [[glomerulonephritis]] (GN) cases are driven by antibody-mediated injury (e.g., immune complex deposition, anti-GBM antibodies) or alternate complement pathway activation, **[[Cell Mediated Immunity#Cell-Mediated Immunity|cell-mediated immunity]]** plays a primary pathogenic role in specific glomerular pathologies. In these conditions, [[T cells]] and their secreted [[Cytokines|cytokines]] act as the primary mediators of glomerular damage. 

*(Note: The provided sources primarily detail antibody-mediated mechanisms for most GN types, but explicitly identify the following conditions as being driven by cell-mediated processes.)*

> [!warning] Diagram Alert
> Flowchart illustrating the activation of T-cells and subsequent cytokine release leading to podocyte foot process effacement in the glomerulus

### Key Glomerular Diseases Driven by Cell-Mediated Immunity

#### 1. [[Minimal Change Disease]] (Lipoid Nephrosis)
Minimal Change Disease is the prototypical example of a glomerular disease where injury is directly mediated by cell-mediated immunity rather than by [[antibodies]] or immune complexes.

*   **Pathogenesis:** Glomerular damage is specifically mediated by cytokines released from activated T cells.
*   **Target of Injury:** These T-cell cytokines cause structural alterations in the glomerular basement membrane (GBM) and podocytes, leading to the characteristic **effacement of foot processes**.

**Diagnostic Features:**
| Diagnostic Modality | Classic Findings |
| :--- | :--- |
| **Light Microscopy (H&E)** | Normal-appearing glomeruli. Lipid may be seen in proximal tubule cells. |
| **Electron Microscopy (EM)** | Effacement (fusion) of foot processes. |
| **Immunofluorescence (IF)** | Negative (No immune complex deposits). |

**Clinical Correlation:**
*   **Presentation:** It is the most common cause of [[General Medicine/Jignotes/Renal/Nephrotic Syndrome]] in Caucasian adults and children, presenting with highly selective [[proteinuria]] (loss of albumin but retention of larger immunoglobulins). 
*   **Treatment Response:** Because the pathogenesis is T-cell mediated, patients typically show an **excellent response to steroids**, which effectively suppress cell-mediated immunity and cytokine production.

> **Mnemonic:**
> To easily remember the core features of Minimal Change Disease, think **"T-C-E-L-L-S"**:
> *   **T** - **T**-cell cytokine mediated
> *   **C** - **C**hildren (classic demographic)
> *   **E** - **E**ffacement of foot processes
> *   **L** - **L**ipoid nephrosis (lipid accumulation in proximal tubules)
> *   **L** - **L**ight microscopy is completely normal
> *   **S** - **S**teroid responsive (excellent prognosis)

#### 2. [[Granulomatosis with Polyangiitis]] ([[Wegener Granulomatosis]])
While primarily a systemic vasculitis, this disease causes a severe form of GN driven by aberrant cell-mediated immunity.

*   **Pathogenesis:** The disease represents a **T-cell-mediated hypersensitive response** to an inhaled infectious or environmental agent in genetically predisposed individuals. This pathological cell-mediated response triggers the formation of necrotizing granulomas and extensive tissue destruction.
*   **Glomerular Lesion:** The T-cell mediated inflammation leads directly to a **focal necrotizing crescentic glomerulonephritis**.
*   **Classification:** It is categorized under **Type III Rapidly Progressive Glomerulonephritis (RPGN)**.
*   **Pauci-Immune:** Unlike Type I and Type II RPGN, this variant is "pauci-immune," meaning it is defined by a lack of substantial antibody or immune complex deposits on immunofluorescence. This confirms that the damage is primarily cellular rather than humoral.

**Clinicopathological Triad:**
The classic triad of this T-cell mediated disease includes:
1.  Necrotizing granulomas of the upper and/or lower respiratory tracts.
2.  Focal necrotizing granulomatous [[vasculitis]] of small- to medium-sized vessels.
3.  Focal necrotizing crescentic glomerulonephritis.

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
