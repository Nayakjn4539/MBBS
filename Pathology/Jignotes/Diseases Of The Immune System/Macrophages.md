---
status: pending
tags: []
subject: Pathology
topic: Diseases Of The Immune System
up: 146
---


# Macrophages in the Immune System

### Overview and Origin
Macrophages are the master cells of the [[mononuclear phagocyte system]] (MPS) and are essential components of both innate and adaptive immunity. They are derived from bone marrow stem cells and circulate in the blood as immature cells before migrating into tissues to mature. 

**Steps in Mononuclear Cell Differentiation:**
Hematopoietic stem cell ➔ Monoblast ➔ Monocyte (in peripheral blood) ➔ Macrophage (in tissues)

Circulating [[monocytes]] constitute about 5% of peripheral leukocytes. They remain in the circulation for about 3 days before crossing the endothelium to enter tissues, where they undergo transformation into mature tissue-specific macrophages.

> [!warning] Diagram Alert
> Flowchart illustrating the differentiation of a hematopoietic stem cell into a circulating monocyte and finally into various tissue-specific macrophages

### Nomenclature of Tissue-Specific Macrophages
Depending on their anatomical location, macrophages undergo specific morphological and functional adaptations and are assigned unique names.

| Tissue / Organ | Name of Macrophage |
| :--- | :--- |
| Liver | [[Kupffer cells]] |
| Lungs | Alveolar macrophages or Dust cells |
| Central Nervous System | Microglial cells |
| Bone | [[Osteoclasts]] |
| Skin | [[Langerhans Cell Histiocytosis\|Langerhans cells]] (Dendritic histiocytes) |
| Placenta | Hofbauer cells |
| Kidney | Mesangial cells |
| Spleen (Sinusoids) | Littoral cells |
| Lymph node (Germinal centers) | Tingible body macrophages |

---

### Core Functions of Macrophages
Macrophages are highly active metabolic cells equipped with numerous surface receptors that allow them to perform three primary functions in immunity and inflammation:

#### 1. Phagocytosis
*   **Antigen Recognition:** Macrophages express receptors for opsonins (like the Fc fragment of [[IgG]] and C3b complement protein) and pattern recognition receptors (like Toll-like receptors) to identify foreign bodies.
*   **Engulfment and Killing:** They engulf microbes forming a phagosome, which fuses with lysosomes to form a phagolysosome. The microbes are then destroyed via oxygen-dependent mechanisms (using [[reactive oxygen species]] and [[nitric oxide]]) or oxygen-independent mechanisms (using acid hydrolases and lysozyme).

#### 2. Secretory Functions
Activated macrophages act as miniature factories, secreting a vast array of biologically active products that mediate inflammation and tissue repair:
*   **Pro-inflammatory Mediators:** Secretion of [[Cytokines|cytokines]] (such as Interleukin-1 (IL-1), Interleukin-6 (IL-6), [[Interleukins|Interleukin-12]] (IL-12), and Tumor necrosis factor-alpha (TNF-α)) and lipid mediators like [[prostaglandins]] and [[leukotrienes]].
*   **Wound Healing Proteins:** Secretion of enzymes and growth factors essential for repair, including collagenase, elastase, fibroblast growth factor (FGF), and angiogenesis factors.
*   **Systemic Effects:** Elaboration of acute phase reactants such as fibronectin and complement components.

#### 3. Antigen Presentation (Role in Adaptive Immunity)
When macrophages cannot independently lyse a resistant microbe, they act as highly efficient [[Antigen Presenting Cells|antigen-presenting cells]] (APCs).
*   They process the phagocytosed protein antigens into small peptide fragments.
*   These fragments are displayed on their cell surface bound to [[Major Histocompatibility Complex]] (MHC) class II molecules.
*   This complex is presented to immunocompetent [[T lymphocytes]] (specifically CD4+ T-helper cells), thereby initiating a targeted adaptive immune response.

---

### Macrophage Activation States
Based on the specific immune stimuli they receive, macrophages can be polarized into two distinct functional phenotypes:

#### Classical Activation (M1 Macrophages)
*   **Triggered by:** Microbial products (e.g., lipopolysaccharide/endotoxin) and Interferon-gamma (IFN-γ) secreted by TH1 cells.
*   **Primary Role:** Pro-inflammatory and highly microbicidal.
*   **Mechanism:** Upregulates production of nitric oxide (NO) and reactive oxygen species (ROS) to kill microbes. Secretes pro-inflammatory cytokines (IL-1, IL-12, TNF-α) to amplify the immune response.

#### Alternative Activation (M2 Macrophages)
*   **Triggered by:** Interleukin-4 (IL-4) and Interleukin-13 (IL-13) produced by TH2 cells and other leukocytes.
*   **Primary Role:** Anti-inflammatory, parasitic defense, and promotion of tissue repair/fibrosis.
*   **Mechanism:** Inhibits the classical activation pathway. Secretes Transforming growth factor-beta (TGF-β) and Interleukin-10 (IL-10), which promote [[angiogenesis]], activate fibroblasts, and stimulate collagen synthesis.

> **Mnemonic:** 
> **M1** makes microbes **done** (dead via inflammation).
> **M2** makes tissue **new** (tissue repair and fibrosis).

---

### Role in Chronic and Granulomatous Inflammation
Macrophages are the hallmark cells of [[chronic inflammation]]. If an offending agent is difficult to eradicate (e.g., *[[Mycobacterium tuberculosis]]*, fungal infections, or foreign bodies), macrophages undergo specialized morphological changes mediated by Interferon-gamma (IFN-γ):
*   **Epithelioid Cells:** Macrophages transform into plump cells with abundant pink granular cytoplasm that resemble epithelial cells, losing their phagocytic capacity but increasing their secretory functions.
*   **Multinucleated Giant Cells:** Activated epithelioid cells fuse together to form giant cells (e.g., Langhans giant cells with a horseshoe nuclear arrangement in tuberculosis, or foreign body giant cells with haphazardly arranged nuclei).

> [!warning] Diagram Alert
> Microscopic illustration comparing normal tissue macrophages, epithelioid cells, and the formation of multinucleated Langhans giant cells in a granuloma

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
