---
status: pending
tags: []
subject: Pathology
topic: Kidney
up: 682
---

# Crescentic Rapidly Progressive Glomerulonephritis

### Rapidly Progressive Glomerulonephritis (RPGN) / Crescentic Glomerulonephritis

Rapidly progressive glomerulonephritis (RPGN) is a highly aggressive clinical syndrome characterized by a rapid and progressive loss of [[Renal Function Tests|renal function]]. It presents with classical features of [[Nephritic Syndrome|acute nephritic syndrome]], including [[proteinuria]], and progresses to severe [[acute renal failure]] leading to death within weeks to months if left untreated. 

The defining histological hallmark, regardless of the underlying etiology, is the formation of prominent glomerular crescents. Hence, the condition is morphologically termed crescentic glomerulonephritis.

#### Pathogenesis and Classification
RPGN is not a single specific disease but a syndrome that can be triggered by systemic conditions or diseases localized to the kidney. Based on the underlying immunological mechanisms and [[immunofluorescence]] patterns, it is classified into three distinct categories:

*   **Type I RPGN (Anti-GBM disease)**: Caused by autoantibodies directed against fixed intrinsic tissue antigens on the glomerular basement membrane (GBM). The classic example is [[Goodpasture syndrome]], where the antibody targets the noncollagenous domain of the alpha-3 chain of collagen type IV in the GBM. 
*   **Type II RPGN (Immune complex disease)**: Results from the deposition of circulating or locally formed immune complexes within the glomerulus. This type can arise as a complication of [[acute proliferative glomerulonephritis]] (post-infectious) or systemic autoimmune diseases like [[systemic lupus erythematosus]].
*   **Type III RPGN (Pauci-immune disease)**: Characterized by the lack of significant immune deposits in the glomeruli. It is strongly associated with circulating antineutrophil cytoplasmic antibodies (ANCAs), linking it to systemic vasculitides.

> **Mnemonic to remember RPGN Immunofluorescence (IF) Patterns:**
> **"1 Line, 2 Grains, 3 is a Drain"**
> *   **Type 1** = **Line**ar deposits (Anti-GBM).
> *   **Type 2** = **Gran**ular deposits (Immune complexes).
> *   **Type 3** = **Drain**ed of immune deposits (Pauci-immune / Negative).

#### Morphologic Features
The diagnosis of RPGN is heavily reliant on biopsy evaluation demonstrating the characteristic structural damage and identifying the immunological subtype.

*   **Light Microscopy (LM)**: The glomeruli show marked proliferation and the diagnostic epithelial crescents forming along the glomerular basement membrane and filling up Bowman's space. 
*   **Electron Microscopy (EM) & Immunofluorescence Microscopy (IFM)**: Finding vary significantly by the pathogenetic type (see table below).

> [!warning] Diagram Alert
> ultrastructure of a portion of a glomerular lobule showing epithelial crescent formation filling Bowman's space, and subepithelial granular deposits characteristic of RPGN.

#### Distinguishing Features of the Three Main Categories of RPGN
The differentiating characteristics of the three main types of rapidly progressive glomerulonephritis are summarized below:

| Feature | Type I RPGN | Type II RPGN | Type III RPGN |
| :--- | :--- | :--- | :--- |
| **Pathogenetic Mechanism** | Anti-GBM disease | Immune complex disease | Pauci-immune disease |
| **Light Microscopy (LM)** | Proliferation, crescents along GBM | Proliferation, crescents | Proliferation, crescents |
| **Electron Microscopy (EM)** | Linear deposits | Subepithelial deposits | No deposits |
| **Immunofluorescence Microscopy (IFM)** | Linear [[IgG]], C3 (homogeneous, diffuse) | Granular IgG, C3 | Negative |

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
