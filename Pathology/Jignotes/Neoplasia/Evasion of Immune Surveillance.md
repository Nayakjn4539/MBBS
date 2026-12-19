---
status: pending
tags: []
subject: Pathology
topic: Neoplasia
up: 230
---


# Evasion of Immune Surveillance in Neoplasia

The immune system normally acts as a continuous patrol to recognize and destroy transformed cells, a concept known as **immune surveillance**. The existence of this protective mechanism is clinically substantiated by the significantly increased frequency of cancers in immunodeficient hosts (e.g., patients with [[Acquired immunodeficiency syndrome]] ([[AIDS]]) or those receiving immunosuppressive therapy post-transplantation). However, successful malignant tumors acquire the hallmark ability to evade or resist these host immune effector mechanisms, allowing them to proliferate unchecked.

> [!warning] Diagram Alert
> Flowchart illustrating the interaction between tumor cells and T-cells, detailing mechanisms of immune evasion such as MHC downregulation, antigen masking, and activation of inhibitory immune checkpoints like PD-1/PD-L1

### Mechanisms of Immune Evasion by Cancers

Cancer cells utilize multiple overlapping strategies to escape detection and destruction by the host immune system. These mechanisms allow tumors to survive in an otherwise immunocompetent host.

**1. Selective Outgrowth of Antigen-Negative Variants**
*   Tumor cells exhibit high genetic instability. During tumor progression, strongly immunogenic subclones are targeted and eliminated by the immune system.
*   This exerts a selective pressure that favors the survival and overgrowth of **antigen-negative variants**—tumor cells that have stopped expressing the specific tumor antigens (such as neoantigens or viral oncoproteins) that the immune system recognizes.
*   As a result, the tumor essentially "hides" from the immune system.

**2. Downregulation or Loss of MHC Antigens**
*   CD8+ cytotoxic T cells (CTLs) require tumor antigens to be presented on the cell surface by [[Major Histocompatibility Complex]] (MHC antigens) Class I molecules.
*   Tumor cells frequently acquire mutations that lead to the decreased expression or complete absence of **MHC Class I molecules**.
*   Without MHC Class I expression, the cytotoxic T lymphocytes cannot recognize the tumor cells, rendering the cellular immune response ineffective.

**3. Activation of Inhibitory Immune Checkpoints**
Tumors actively suppress T-cell activation by engaging normal immunoregulatory pathways (immune checkpoints) that normally exist to prevent autoimmunity.
*   **PD-1 / PD-L1 Pathway:** Tumor cells frequently upregulate the expression of **Programmed Death Ligand 1 (PD-L1)** and **PD-L2**. When these ligands bind to the **PD-1 receptor** on the surface of activated T-cells, it transmits an inhibitory signal that dampens T-cell effector functions and induces T-cell exhaustion or apoptosis. 
    *   *Example:* [[Hodgkin lymphoma]] is strongly associated with PD-1 ligand gene amplification, which is a primary mechanism by which Reed-Sternberg cells evade host immunity.
*   **CTLA-4 Pathway:** Tumors can also exploit the **Cytotoxic T-lymphocyte-associated protein 4 (CTLA-4)** surface molecule, which competes with costimulatory receptors (like CD28) to turn off T-cell activation.

**4. Secretion of Immunosuppressive Factors**
Tumor cells, as well as the surrounding recruited stromal cells, secrete a variety of soluble factors that create a profoundly immunosuppressive microenvironment. 
*   **Immunosuppressive Cytokines:** Tumors secrete factors such as **[[Interleukins|Interleukin-10]] (IL-10)**, **Transforming growth factor-beta ([[Cytokines|TGF-β]])**, and **Galectin-1**.
*   **Effects:** These factors suppress the **Th1 immune response** (which is critical for cell-mediated tumor destruction) and actively recruit and enhance the function of **Regulatory T cells (Tregs)**. 
*   Tregs further suppress local cytotoxic T cell responses, providing a safe haven for the tumor to grow.

### Clinical and Therapeutic Significance

Understanding these evasion mechanisms has led to a paradigm shift in modern oncology, moving towards therapies that "unmask" the tumor and reactivate the patient's own immune system.

*   **Immune Checkpoint Inhibitors:** Monoclonal antibodies designed to block the inhibitory pathways (anti-PD-1, anti-PD-L1, and anti-CTLA-4 antibodies) prevent the tumor from turning off T-cells. 
*   By blocking the PD-1 receptor or the CTLA-4 molecule, the inhibitory signals are abrogated, allowing the primed cytotoxic T lymphocytes to successfully recognize and kill the tumor cells.
*   *Clinical Correlation:* Cancers with a high mutational burden (e.g., due to mismatch repair defects) generate more neoantigens and are often highly responsive to these checkpoint inhibitors.

### Summary of Immune Evasion Strategies

| Mechanism of Evasion | Primary Cellular Target/Component | Pathologic Consequence |
| :--- | :--- | :--- |
| **Antigen Loss** | Tumor antigens | Selective survival of invisible clonal variants |
| **MHC Downregulation** | MHC Class I molecules | Failure of CD8+ cytotoxic T cells to recognize tumor |
| **Immune Checkpoints** | PD-L1, PD-1 receptor, CTLA-4 | Active inhibition and exhaustion of attacking T-cells |
| **Suppressive Cytokines** | IL-10, TGF-β, Regulatory T cells | Creation of a hostile microenvironment for Th1 immune response |

> **Mnemonic for Tumor Immune Evasion:** 
> **MASC**
> **M**HC loss (downregulation prevents recognition)
> **A**ntigen negative variants (hiding from the immune system)
> **S**uppressive cytokines (IL-10, TGF-β recruiting Tregs)
> **C**heckpoints (PD-1/PD-L1 and CTLA-4 causing T-cell exhaustion)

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
