---
status: pending
tags: []
subject: Physiology
topic: Physiology Of Immunity
up: 501
---

# Antigen Presenting Cells

### Definition and Overview
[[Antigen Presenting Cells|Antigen-presenting cells]] (APCs) are specialized immune cells that are essential for initiating the acquired immune response. While [[B lymphocytes]] can recognize intact antigens, [[T lymphocytes]] can only respond to antigens when they are partially digested and presented bound to specific cell surface molecules known as [[major histocompatibility complex]] (MHC) proteins. APCs serve as the crucial mediators that capture, process, and present these antigens to T cells to trigger cellular and humoral immunity.

### Types of Antigen Presenting Cells
There are three major types of professional APCs in the human body. 

| Type of APC | Characteristics and Functions |
| :--- | :--- |
| **[[Dendritic cells]]** | The most potent of the antigen-presenting cells. They reside in the submucosa of tissues in a resting, immature state, functioning as sentinels to capture and process antigen. Once an antigen is captured, they mature and migrate to the local draining [[lymph nodes]] (e.g., mediastinal nodes for the lungs) to present the antigen to [[T cells]]. |
| **[[Macrophages]]** | Derived from circulating [[monocytes]] and distributed throughout the body as part of the [[mononuclear phagocyte system]]. Depending on the tissue, they include [[Kupffer cells]] (liver), alveolar macrophages (lungs), microglia (brain), and [[Langerhans Cell Histiocytosis\|Langerhans cells]] (skin). They phagocytose foreign material and present antigens to lymphocytes. |
| **B lymphocytes** | Although they produce antibodies, they also act as APCs. They process antigens and present them to [[Helper T cells]], which in turn secrete cytokines that stimulate the B cells to divide and form plasma cells that produce large amounts of target-specific antibodies. |

*Mnemonic to remember the three main APCs:* **M**y **B**ig **D**og
*   **M**acrophages
*   **B** lymphocytes
*   **D**endritic cells

### Mechanism of Antigen Processing and Presentation
When a pathogen or foreign material enters the body, APCs undergo a highly structured sequence of intracellular events to process the antigen.

> [!warning] Diagram Alert
> Flowchart detailing the steps of antigen processing, showing phagocytosis, vesicle fusion with MHC II, and exocytosis onto the cell membrane of the APC

1. **Phagocytosis:** The APC engulfs the foreign antigen (e.g., bacteria, viruses) into an intracellular vesicle.
2. **Partial Digestion:** Inside the vesicle, the antigen is partially digested into small peptide fragments. The peptides picked up for presentation by MHC II molecules generally contain 13–17 amino acids.
3. **MHC II Binding:** Within the fused vesicles, the digested antigen fragments bind tightly to newly synthesized MHC II molecules. 
4. **Exocytosis and Incorporation:** The vesicle containing the MHC-antigen complex undergoes exocytosis. During this process, the complex is incorporated directly into the cell membrane of the APC, displaying the antigen on the cell surface.

### The Immunologic Synapse and T-Cell Activation
Once the APC displays the MHC-antigen complex, it migrates into the lymphatic tissue or circulates in the blood to find a specific T cell. 

The physical junction formed between the APC and the T cell during this interaction is termed the immunologic synapse. Full activation of the T cell strictly requires **two simultaneous signals** at this synapse:
*   **First Signal:** Produced by the binding of the digested peptide fragment (presented on the MHC II molecule) directly to the T cell receptor (TCR).
*   **Second Signal:** Produced by the joining of surrounding complementary adhesion proteins and co-stimulatory molecules present in the immunologic synapse between the APC and the T cell.

*Note:* If the first signal occurs but the second signal does not, the T cell becomes unresponsive and is inactivated. 

### Subsequent Immune Responses
Upon successful formation of the immunologic synapse and reception of both signals, the APC (often a macrophage or dendritic cell) secretes [[Cytokines|cytokines]], such as Interleukin-1 (IL-1), which further activate the T cell. The activated CD4 T cell (Helper T cell) then produces Interleukin-2 (IL-2), which acts in an autocrine fashion to cause the T cell to rapidly multiply and form a clone. These helper cells can then promote B cell activation to produce antibodies or activate cytotoxic CD8 T cells for direct cell killing.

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
