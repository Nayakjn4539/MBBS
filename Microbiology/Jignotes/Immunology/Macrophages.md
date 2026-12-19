---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 376
---

# Macrophages 

### Origin and Development
Macrophages are essential components of the [[mononuclear phagocyte system]] and play a critical role in both [[innate immunity]] and [[adaptive immunity]]. 
*   **Origin:** They originate from the bone marrow via a separate hematopoietic lineage, specifically from granulocyte-monocyte progenitor cells.
*   **Blood Transit:** They enter the peripheral blood as [[monocytes]] (the largest blood cells, measuring 12–20 µm). Monocytes do not divide and circulate for an average transit time of about 8 hours.
*   **Tissue Maturation:** Upon migrating into tissues, monocytes transform into mature macrophages. 

**Key differences between Monocytes and Macrophages:**
*   Macrophages are 5–10 times larger.
*   They contain significantly more lysozymes and cellular organelles.
*   They exhibit far greater phagocytic activity and produce more lytic enzymes and [[Cytokines|cytokines]].
*   They have a much longer lifespan in tissues (ranging from months to years).

### Types of Macrophages
1.  **Free (Wandering) Macrophages:** Highly motile cells that travel via amoeboid movement throughout tissues to actively hunt pathogens.
2.  **Fixed (Resting) Macrophages:** Non-motile cells that reside permanently in specific tissues, acting as localized sentinels.

### Tissue-Specific Nomenclature
Depending on their anatomical location, fixed macrophages are given specific names. 

**Mnemonic to remember tissue macrophages:**
* **K**ids **M**ake **M**ud **A**rt **O**ut **E**verywhere **H**ere* 
*(**K**upffer, **M**icroglia, **M**esangial, **A**lveolar, **O**steoclasts, **E**pithelioid, **H**istiocytes)*

| Anatomical Site | Macrophage Designation |
| :--- | :--- |
| Peripheral blood | Monocytes |
| Liver | [[Kupffer cells]] |
| Brain | Microglial cells |
| Kidney | Mesangial cells |
| Lungs | Alveolar macrophages |
| Bone | [[Osteoclasts]] |
| Connective tissue | Histiocytes |
| Placenta | Hofbauer cell |
| Lymphoid follicle | Tingible body macrophage |
| Inflammation sites | Epithelioid cells, Langhans giant cells (multinucleated) |

### Core Functions in Immunology

#### 1. Phagocytosis
The primary function of macrophages is the engulfment and destruction of foreign microbes and debris.
*   **Engulfment:** The macrophage extends small pseudopodia to envelop the foreign particle.
*   **Vesicle Formation:** The membranes of the pseudopodia fuse to form a phagosome.
*   **Digestion:** The phagosome fuses with a lysosome to form a phagolysosome. 
*   **Microbial Killing:** Occurs via two pathways:
    *   *Oxygen-independent killing:* Mediated by the degradation action of [[Lysosomes#Lysosomal Enzymes|lysosomal enzymes]].
    *   *Oxygen-dependent killing:* Mediated by the generation of highly toxic free radicals.

> [!warning] Diagram Alert
> Flowchart showing the steps of phagocytosis: Microbe attachment -> Pseudopodia extension -> Phagosome formation -> Fusion with lysosome -> Phagolysosome -> Microbial destruction

#### 2. Antigen Presentation
Macrophages act as professional [[Antigen Presenting Cells|antigen-presenting cells]] (APCs), bridging innate immunity and [[acquired immunity]].
*   They trap and process microbial antigens into smaller antigenic peptides.
*   These peptides are complexed with MHC class II molecules on the macrophage surface.
*   The complex is presented to naive [[helper T cells]] ([[Cell Mediated Immunity|CD4 T cells]]) to induce a specific immune response.
*   **[[Antigen Presentation#MHC Restriction|MHC restriction]]:** The [[T cells]] will only recognize the processed antigen if both the macrophage and the T cell possess matching MHC genes.

#### 3. Secretion of Biologically Active Products
Once activated, macrophages secrete a vast array of effector molecules that mediate inflammation, tissue repair, and immune regulation.

| Category | Specific Secretory Products |
| :--- | :--- |
| **Enzymes** | Lysozyme, acid hydrolases, elastases, phosphatases, lipases, collagenases |
| **Reactive Oxygen Intermediates (ROI)** | Superoxide anion, Hydroxyl radicals, [[Hydrogen Peroxide as Disinfectant\|Hydrogen peroxide]], Hypochlorite anion |
| **Reactive Nitrogen Intermediates (RNI)** | [[Nitric oxide]], Nitrogen dioxide, Nitrous acid |
| **Cytokines** | Interleukin-1 (IL-1), [[Cytokines\|IL-6]], IL-8, [[Interleukins\|IL-12]], Tumor necrosis factor-alpha (TNF-α), [[Interferon alpha]], Interferon beta |
| **Growth Factors** | Colony stimulating factor (CSF) |

*Clinical Note on Secretions:* Interleukin-1 promotes fever and inflammatory responses; [[Biological DMARDs TNF-alpha inhibitors|TNF-alpha]] mediates antitumor activity and systemic inflammation; and Colony stimulating factor promotes hematopoiesis.

### Macrophage Activation
Macrophages exist in a resting state but become highly potent **activated macrophages** when exposed to specific cytokines, most notably Interferon-gamma (IFN-γ) secreted by Th1 cells.
*   **Enhanced Capabilities:** Activated macrophages exhibit heightened phagocytic activity, increased expression of MHC class II molecules, and massive secretion of cytokines and free radicals.
*   **Intracellular Defense:** They are the primary defense mechanism against intracellular organisms such as *[[Mycobacterium tuberculosis]]*, *[[Mycobacterium leprae]]*, and *[[Leishmaniasis|Leishmania]]*.

### Clinical Significance and Microbial Evasion

*   **Trojan Horse in HIV:** In [[Human immunodeficiency virus]] (HIV) infections, cells of the monocyte-macrophage lineage are infected but not rapidly killed. They act as a reservoir and transport the virus to different organs. Infection of microglial cells in the brain leads to AIDS encephalopathy (severe dementia), while excessive Tumor necrosis factor production by infected macrophages leads to the severe wasting syndrome seen in late-stage AIDS.
*   **Evasion Mechanisms:** Certain pathogens have evolved to survive inside macrophages. For example, *Mycobacterium tuberculosis* prevents phagosome-lysosome fusion, and *[[Listeria monocytogenes]]* produces enzymes like [[superoxide dismutase]] to neutralize oxidative bursts, allowing them to multiply intracellularly. *Leishmania* species thrive specifically inside the phagolysosome of the macrophage, leading to eventual cell rupture and dissemination.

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
