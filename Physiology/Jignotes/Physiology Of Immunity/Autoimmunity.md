---
status: pending
tags: []
subject: Physiology
topic: Physiology Of Immunity
up: 510
---

# Autoimmunity

**Definition and Core Concept**
*   Autoimmunity is a pathophysiological condition arising from the failure of immune tolerance, which is the normal physiological process where negative selection (or clonal deletion) eliminates lymphocyte precursors that are reactive to self-antigens. 
*   When this protective mechanism goes awry, the immune system aberrantly targets and destroys cells expressing normal host proteins, leading to severe [[inflammation]] and tissue destruction.

> [!warning] Diagram Alert
> Flowchart illustrating the failure of negative selection in the thymus and bone marrow, leading to the release of self-reactive T cells and B cells into the peripheral circulation and subsequent attack on host tissues

**Classification of Autoimmune Disorders**
[[Autoimmune diseases]] can be classified based on their primary mediators and their target distribution:
1. **By Immune Mediator**:
   * **B cell-mediated autoimmunity**: Driven by the production of autoantibodies against host tissues.
   * **T cell-mediated autoimmunity**: Driven by cytotoxic T cells or [[helper T cells]] that orchestrate [[cellular immunity]] against host cells.
2. **By Target Distribution**:
   * **Organ-specific autoimmunity**: The immune attack is highly localized to a specific organ or gland (e.g., targeting only the pancreas).
   * **Systemic autoimmunity**: The immune attack affects multiple organs and tissues throughout the body (e.g., [[systemic lupus erythematosus]]).

**Mechanisms of Autoimmunity**
*   **Defective Negative Selection**: Failure of the body to delete self-reactive [[lymphocytes]] during their maturation and development.
*   **Molecular Mimicry**: Occurs when a foreign pathogen possesses an epitope that is structurally similar to a host self-antigen. An immune response mounted against the pathogen mistakenly cross-reacts with host tissues. A classic example is exposure to a specific streptococcal toxin, which triggers an immune response that cross-reacts with tissues in the joints and heart valves.
*   **Receptor Modulation**: In certain instances, autoantibodies bind directly to cellular receptors. Depending on the disease, these [[antibodies]] may either block normal receptor function or inappropriately activate the receptors.

**Common Autoimmune Diseases and Their Targets**

| Autoimmune Disease | Primary Target / Pathophysiology |
| :--- | :--- |
| **[[Type 1 diabetes mellitus]]** | Autoantibodies and immune cells attack the pancreatic islet B cells (beta cells), leading to a loss of insulin production. |
| **[[Myasthenia gravis]]** | Antibodies bind to and block/destroy nicotinic cholinergic receptors at the neuromuscular junction, resulting in progressive muscle weakness. |
| **[[Multiple sclerosis]]** | The immune system attacks myelin basic protein and other components of the myelin sheath covering nerve fibers, severely disrupting neural transmission. |
| **[[Rheumatic fever]]** | Triggered by molecular mimicry following a streptococcal infection; the body becomes immunized against its own tissues, specifically damaging the heart valves and joints. |
| **[[Glomerulonephritis]]** (specific autoimmune types) | The patient becomes immunized against the basement membranes of the glomeruli in the kidneys. |

> **Mnemonic for Common Autoimmune Pathologies:**
> **M**any **M**edical **R**esidents **T**reat **G**lomerulonephritis
> *   **M**ultiple sclerosis
> *   **M**yasthenia gravis
> *   **R**heumatic fever
> *   **T**ype 1 diabetes mellitus
> *   **G**lomerulonephritis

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
