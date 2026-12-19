---
status: pending
tags: []
subject: Pathology
topic: Inflammation And Repair
up: 52
---


# Macrophage Activation in Inflammation and Repair

[[Macrophages]] are the dominant cellular players in [[chronic inflammation]] and tissue repair. They are tissue-based phagocytes derived from circulating [[monocytes]] that emigrate from the bloodstream into the tissues early in inflammation. Once in the extravascular tissue, these cells undergo a transformation into larger, more active phagocytic cells known as macrophages. 

### Tissue-Specific Macrophages (Mononuclear Phagocyte System)
Before discussing activation, it is crucial to recognize that macrophages reside in various tissues and are assigned specific names, collectively forming the [[mononuclear phagocyte system]] (previously called the reticuloendothelial system):

| Tissue / Organ | Specific Name of Macrophage |
| :--- | :--- |
| Liver | [[Kupffer cells]] |
| Central Nervous System | Microglia |
| Bone | [[Osteoclasts]] |
| Lungs | Alveolar macrophages (Dust cells) |
| Lymph Nodes | Sinus histiocytes |
| Placenta | Hofbauer cells |
| Kidney | Mesangial cells |

### Features of an Activated Macrophage
When a macrophage is stimulated by injury or infection, it undergoes "activation". An activated macrophage exhibits the following salient features compared to a resting monocyte:
*   **Increased cell size**.
*   **Increased levels of lysosomal enzymes**.
*   **Highly active metabolism**.
*   **Enhanced ability to phagocytose and kill** invading microbes.
*   **Secretion of a large variety of biologically active products** (e.g., [[Cytokines|cytokines]], growth factors).

---

### Pathways of Macrophage Activation
Macrophage activation occurs via two distinct, polarization pathways depending on the stimulating cytokine environment: the **Classical Activation Pathway (M1)** and the **Alternative Activation Pathway (M2)**.

#### 1. Classically Activated Macrophages (M1)
The M1 pathway is primarily **pro-inflammatory** and is designed to combat infections and destroy invading pathogens.
*   **Triggers:** Stimulated by microbial products such as [[Septic Shock|endotoxin]] / lipopolysaccharide (LPS), and by interferon-gamma (IFN-γ) secreted by Th1 cells.
*   **Major Secretions:** 
    *   Microbicidal substances: [[Reactive oxygen species]] (ROS), [[nitric oxide]] (NO), and [[Lysosomes#Lysosomal Enzymes|lysosomal enzymes]].
    *   Pro-inflammatory cytokines: Interleukin-1 (IL-1), [[Interleukins|Interleukin-12]] (IL-12), and tumor necrosis factor (TNF).
*   **Core Functions:** Phagocytosis, robust killing of microbes, and promotion of acute and chronic inflammation.

#### 2. Alternatively Activated Macrophages (M2)
The M2 pathway is primarily **anti-inflammatory** and plays a crucial role in [[tissue repair]], angiogenesis, and fibrosis.
*   **Triggers:** Stimulated by cytokines other than IFN-γ, most notably Interleukin-4 (IL-4) and Interleukin-13 (IL-13), which are produced by Th2 cells and other immune cells.
*   **Major Secretions:** 
    *   Tissue repair factors: Transforming growth factor-beta (TGF-β), platelet-derived growth factor (PDGF), and various angiogenic factors.
    *   Anti-inflammatory cytokines: Interleukin-10 (IL-10).
*   **Core Functions:** Dampening of the inflammatory response, promotion of [[Wound Healing and Tissue repair|wound healing]], [[fibrosis]], and defense against helminthic (parasitic) infestations.

> **Mnemonic to remember M1 vs M2:**
> *   **M1** = **M**ake **1**nflammation (Pro-inflammatory, destroys microbes).
> *   **M2** = **M**ake **2**issue (Tissue) Repair (Anti-inflammatory, promotes fibrosis and healing).

> [!warning] Diagram Alert
> Flowchart demonstrating the divergence of monocyte differentiation into Classical (M1) pathway driven by IFN-gamma/LPS resulting in microbial killing, versus Alternative (M2) pathway driven by IL-4/IL-13 resulting in tissue repair and fibrosis.

### Comparison: M1 versus M2 Macrophages

| Feature | Classically Activated (M1) | Alternatively Activated (M2) |
| :--- | :--- | :--- |
| **Primary Role** | Pro-inflammatory, Microbicidal | Anti-inflammatory, Tissue Repair / Fibrosis |
| **Activating Stimuli** | IFN-γ, Microbial products (LPS) | [[Interleukins\|IL-4]], IL-13 |
| **T-Cell Subset Linked** | Th1 cells | Th2 cells |
| **Key Secretions** | [[Reactive Oxygen Species\|ROS]], NO, [[Cytokines\|IL-1]], IL-12, TNF | TGF-β, IL-10, Growth factors |
| **End Result** | Pathogen destruction, [[Inflammation]] | Wound healing, [[Angiogenesis]], Scar formation |

---

### Macrophage-Lymphocyte Interaction (Cross-Talk)
In chronic inflammation, macrophages and [[T lymphocytes]] continuously interact in a bidirectional, mutually amplifying loop.
1.  **Antigen Presentation:** Macrophages display processed antigens to [[T cells]] via MHC molecules and secrete IL-12 which stimulates naïve T-cells to differentiate into Th1 cells.
2.  **T-cell Activation:** The activated Th1 cells produce IFN-γ, which is a potent macrophage activator.
3.  **Amplification:** The IFN-γ strongly activates macrophages (classical pathway), causing them to produce more pro-inflammatory cytokines (like TNF and IL-1) and enhanced microbicidal agents.
4.  **Granuloma Formation:** If the offending agent is non-degradable (e.g., *Mycobacterium tuberculosis* or indigestible foreign bodies), this sustained activation drives macrophages to transform into epithelioid cells and fuse into multinucleated giant cells (e.g., Langhans giant cells), leading to [[granulomatous inflammation]].

> [!warning] Diagram Alert
> Cyclic flowchart showing Macrophage presenting antigen and secreting IL-12 to a T-cell, the T-cell differentiating into a Th1 cell and secreting IFN-gamma, which in turn acts back on the macrophage to super-activate it.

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
