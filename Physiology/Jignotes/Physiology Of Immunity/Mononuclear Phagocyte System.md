---
status: pending
tags: []
subject: Physiology
topic: Physiology Of Immunity
up: 491
---

# Mononuclear Phagocyte System

### Mononuclear Phagocyte System (MPS)

The Mononuclear Phagocyte System (previously known as the reticuloendothelial system) is an extensive, body-wide network of highly phagocytic cells. It is a critical component of both [[innate immunity]] and [[acquired immunity]]. The system is primarily composed of circulating [[monocytes]] and the fixed or wandering [[tissue macrophages]] derived from them. 

#### Cellular Origin and Maturation
*   **Origin:** The cells of the MPS originate from the pluripotent hematopoietic stem cells in the bone marrow. 
*   **Development:** They develop through the myeloid stem cell lineage → monoblast → promonocyte → mature monocyte.
*   **Circulation and Tissue Entry:** Monocytes circulate in the peripheral blood for a few hours to a few days. They then migrate into various tissues through diapedesis and differentiate into large, highly actively phagocytic cells known as [[macrophages]]. 

#### Tissue-Specific Classification of Macrophages
Once monocytes settle in different tissues, they differentiate into specialized fixed macrophages adapted to their local microenvironment. 

| Tissue / Organ | Specific Name of Macrophage |
| :--- | :--- |
| **Liver** | [[Kupffer cells]] |
| **Lungs** | Alveolar macrophages |
| **Brain / Central Nervous System** | Microglia |
| **Bone** | [[Osteoclasts]] |
| **Kidney** | Mesangial cells |
| **Skin (Epidermis)** | [[Langerhans Cell Histiocytosis\|Langerhans cells]] |
| **Connective Tissue** | Histiocytes |
| **Spleen and Lymph Nodes** | Red pulp macrophages / Tissue macrophages |
| **Synovium** | Type A cells |

> **Mnemonic to remember the major fixed macrophages:**
> **"M"**y **"L"**ittle **"O"**ctopus **"K"**eeps **"H"**iding **"A"**round **"M"**e!
> *   **M** - Microglia (Brain)
> *   **L** - Langerhans cells (Skin)
> *   **O** - Osteoclasts (Bone)
> *   **K** - Kupffer cells (Liver)
> *   **H** - Histiocytes (Connective Tissue)
> *   **A** - Alveolar macrophages (Lungs)
> *   **M** - Mesangial cells (Kidney)

#### Primary Functions of the MPS
The Mononuclear Phagocyte System serves as the body's second line of cellular defense (after [[Leukocyte Classification#Neutrophils|neutrophils]]) and acts as a bridge between innate and adaptive immune responses.

1.  **[[Phagocytosis]] and Destruction of Pathogens:** 
    *   Macrophages are capable of engulfing far more bacteria (about five times as many) and much larger particles than neutrophils. 
    *   They are heavily relied upon to defend against chronic infections, parasitic infections, and intracellular organisms.
2.  **[[Antigen Presentation]]:** 
    *   Macrophages act as professional [[Antigen Presenting Cells|antigen-presenting cells]] (APCs). 
    *   They process engulfed foreign antigens and display peptide fragments on their cell membrane alongside MHC class II molecules. 
    *   This complex is recognized by the T cell receptor on [[T lymphocytes]], triggering cellular immunity.
3.  **Secretion of [[Cytokines]]:** 
    *   Activated macrophages secrete a vast array of chemical mediators, including interleukin-1 (IL-1), interleukin-6 (IL-6), [[Interleukins|interleukin-12]] (IL-12), and tumor necrosis factor (TNF-α). 
    *   These mediators regulate inflammation, induce fever (endogenous pyrogens), and recruit other immune cells.
4.  **Scavenger Function and Erythrocyte Clearance:** 
    *   In the [[spleen]], macrophages line the venous sinuses and phagocytize old, fragile, or abnormal red blood cells. 
    *   They degrade [[hemoglobin]] into [[bilirubin]] and store extracted [[iron]] as [[Iron Storage|ferritin]] or hemosiderin for future [[erythropoiesis]].
5.  **Tissue Repair and Remodeling:**
    *   They clear away cellular debris, necrotic tissue, and apoptotic bodies. 
    *   They release growth factors that stimulate [[Scleroderma|fibroblasts]] and promote [[angiogenesis]] during wound healing.

> [!warning] Diagram Alert
> mechanism of phagocytosis showing chemotaxis adherence ingestion and formation of phagolysosome

#### Mechanism of Phagocytosis by Macrophages
The process by which cells of the MPS engulf and destroy invaders involves a highly coordinated sequence of events:
*   **Chemotaxis:** Migration of the macrophage toward the site of infection along a chemical gradient provided by bacterial toxins or tissue cytokines.
*   **Margination and Diapedesis:** Sticking to the blood vessel wall and squeezing through the [[Mechanisms maintining Fluidity of Blood|endothelium]] into the tissue spaces.
*   **Opsonization and Adherence:** Pathogens coated with [[antibodies]] or complement proteins (like C3b) bind firmly to specific receptors on the macrophage surface.
*   **Ingestion:** The [[cell membrane]] extends pseudopodia around the particle, engulfing it to form an intracellular vacuole called a phagosome.
*   **Digestion and Killing:** The phagosome fuses with [[lysosomes]] to form a phagolysosome. Powerful hydrolytic enzymes and [[reactive oxygen species]] (such as superoxide anion and [[Hydrogen Peroxide as Disinfectant|hydrogen peroxide]]) effectively kill and digest the pathogen.

#### Clinical and Pathological Aspects
*   **Chronic Inflammation:** In the presence of persistent antigens or chronic inflammation (e.g., [[Tuberculosis]]), normal macrophages can undergo morphological changes to become epitheloid cells. These cells can further fuse together to form large multinucleate giant cells to wall off the indigestible pathogen within a granuloma.
*   **[[Lysosomal Storage Diseases]]:** Because the MPS is responsible for clearing cellular debris, genetic deficiencies in specific [[Lysosomes#Lysosomal Enzymes|lysosomal enzymes]] cause toxic accumulations of undigested substrates within macrophages. This leads to massive enlargement of organs rich in MPS cells, such as [[Chronic Liver Disease|hepatosplenomegaly]] seen in [[Gaucher disease]] and [[Niemann-Pick disease]].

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
