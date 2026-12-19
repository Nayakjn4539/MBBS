---
status: pending
tags: []
subject: Physiology
topic: Hormone Physiology
up: 801
---

# Autocrine Signaling

Autocrine signaling is a specialized mechanism of cellular communication in which a signaling cell secretes a molecule (such as a Functional Organization Of The Human Body And Control Of Internal Environment or cytokine) that binds to receptors located on its own [[plasma membrane]] or on identical cells of the same type. This local action allows the cell to regulate its own physiological functions or coordinate activities among a homogeneous group of cells.

> [!warning] Diagram Alert
> illustration showing a signaling cell secreting chemical messengers into the extracellular space that subsequently bind to receptors on its own surface

#### Key Characteristics
*   **Target:** The primary target is the signaling cell itself or nearby cells of the exact same type.
*   **Distance:** It operates over very short distances, acting locally within the extracellular space rather than entering the systemic circulation.
*   **Purpose:** Often used for self-regulation, cellular proliferation, and rapid amplification of a specific cellular response.

#### Physiological and Pathological Examples

*   **Immune Response Amplification:** During the activation of [[acquired immunity]], an [[Antigen Presenting Cells|antigen-presenting cell]] interacts with a naive CD4 T cell. Once activated, the CD4 T cell produces Interleukin-2 (IL-2). This secreted IL-2 acts in an autocrine fashion by binding to IL-2 receptors on the *same* cell, stimulating the cell to multiply rapidly and form a clone. 
*   **Tumorigenesis and [[Clinical Aspects of Neoplasia|Cancer Cells]]:** Cancer cells frequently exploit autocrine signaling pathways by secreting specific growth factors that bind to their own surface receptors. This creates a continuous, unregulated self-stimulating loop that promotes tumor growth and survival.

#### Comparison of Cellular Signaling Mechanisms

| Signaling Type | Source of Signaling Molecule | Target of Signaling Molecule | Transport Medium |
| :--- | :--- | :--- | :--- |
| **Autocrine signaling** | Signaling cell | The same cell or identical neighboring cells | Local [[extracellular fluid]] |
| **[[Paracrine signaling]]** | Signaling cell | Nearby cells of a *different* type | Local extracellular fluid |
| **[[Endocrine signaling]]** | Endocrine gland | Distant target cells widely dispersed in the body | Systemic bloodstream |
| **Synaptic signaling** | [[Neuron]] | Specific post-synaptic cell (e.g., another neuron or muscle cell) | Across the [[synaptic cleft]] |

#### Mnemonic
**AUTO**crine acts on the **AUTO**mobile's own driver! (The cell sending the message is the exact same one receiving it).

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
