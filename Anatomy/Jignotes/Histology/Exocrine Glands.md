---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 57
---

# Exocrine Glands

### General Architecture and Origin of Exocrine Glands

Exocrine glands are specialized structures derived from epithelial tissue that secrete their products onto an epithelial surface via a duct system. 
*   **Origin:** They develop as downgrowths (diverticula) from the surface epithelium into the underlying [[mesenchyme]] or [[connective tissue]].
*   **Structure:** The proximal part of the downgrowth forms the duct system, while the distal part differentiates into the secretory end-pieces (acini or tubules). 
*   **Parenchyma vs. Stroma:** The functional secretory units and ducts make up the parenchyma, while the supporting connective tissue framework, which often forms a capsule and dividing septa, is the stroma.

> [!warning] Diagram Alert
> structural classification of exocrine glands showing simple and compound duct branching patterns and shapes of secretory units

### Classification Based on Number of Cells

Exocrine glands can be divided into two fundamental categories based on their cellular composition:

1.  **Unicellular glands:** Consist of a single secretory cell interspersed among non-secretory epithelial cells.
    *   *Example:* [[Goblet cells]] found in the respiratory epithelium and intestinal epithelium. They have a narrow basal stem and a wide apical cup filled with mucinogen granules. 
2.  **Multicellular glands:** Composed of clusters of secretory cells. These can range from simple sheets of secretory cells (like the lining of the [[stomach]]) to complex organs with elaborate ductal trees.

### Classification Based on Duct Branching

In multicellular glands, the complexity of the duct system provides a basis for classification:

*   **Simple glands:** Have an unbranched secretory duct.
    *   *Examples:* [[Sweat glands]], gastric glands, [[crypts of Lieberkühn]], and Meibomian glands.
*   **Compound glands:** Have a highly branched duct system.
    *   *Examples:* Mammary gland, submandibular salivary gland, and [[exocrine pancreas]].

### Classification Based on Shape of Secretory Unit

The morphology of the distal secretory portion varies and is classified as:

*   **Tubular glands:** The secretory unit is shaped like a tube. It can be straight, coiled, or branched.
    *   *Examples:* Intestinal glands (straight), eccrine sweat glands (coiled), gastric glands (branched).
*   **Acinar glands (or Alveolar glands):** The secretory unit is spherical or flask-shaped, possessing a small central lumen.
    *   *Examples:* [[Parotid gland]], exocrine part of pancreas.
*   **Tubuloalveolar glands:** Contain a mixture of both tubular and alveolar secretory units.

### Classification Based on Nature of Secretion

Depending on the biochemical makeup of their secretory products, glands are categorized as serous, mucous, or mixed:

1.  **[[Serous glands]]:**
    *   Produce thin, watery, protein-rich secretions (often containing [[enzymes]] or lysozyme).
    *   **Histology:** Cells are pyramidal with a round, basally located [[nucleus]]. The basal cytoplasm shows basal basophilia due to abundant rough endoplasmic reticulum (rER), while the apical cytoplasm shows apical eosinophilia due to the accumulation of zymogen granules.
    *   *Examples:* Parotid gland, exocrine pancreas, [[lacrimal gland]].
2.  **[[Mucous glands]]:**
    *   Produce thick, viscous secretions rich in [[glycoproteins]] (mucins).
    *   **Histology:** Cells have a flattened nucleus pushed against the basal lamina. The cytoplasm appears pale, empty, or foamy on routine hematoxylin and eosin staining because the water-soluble mucinogen granules are washed out during tissue processing. They stain intensely with periodic acid-Schiff stain (PAS).
    *   *Examples:* Sublingual salivary gland, goblet cells.
3.  **[[Mixed glands]]:**
    *   Contain both serous and mucous secretory units.
    *   **Histology:** Mucous acini are frequently capped by a crescent-shaped collection of serous cells called serous demilunes (Demilunes of Giannuzzi). *Note: Recent rapid-freezing techniques suggest these demilunes are an artifact of conventional fixation caused by the swelling of mucous cells pushing serous cells outward.*
    *   *Examples:* Submandibular salivary gland.

**Comparison Table: Serous vs. Mucous Cells**

| Feature | Serous cells | Mucous cells |
| :--- | :--- | :--- |
| **Shape** | Small pyramidal cells | Large pyramidal or columnar cells |
| **Nucleus** | Round, centrally or basally placed | Flattened, compressed against the base |
| **Cytoplasm (H&E)** | Darkly stained: Basal basophilia & apical eosinophilia | Pale, empty, or foamy appearance |
| **Secretory Granules** | Zymogen granules (enzyme-rich) | Mucinogen granules (mucin-rich) |
| **Lumen of Acinus** | Narrow | Wider |

### Classification Based on Mechanism of Secretion

The cellular method of releasing secretory products divides exocrine glands into three groups:

> **Mnemonic for Secretion Mechanisms:** 
> **M.A.H.**
> **M**erocrine = **M**embrane stays intact (Exocytosis)
> **A**pocrine = **A**pex (apical part) pinches off
> **H**olocrine = **H**ole cell dies (Apoptosis/disintegration)

*   **[[Merocrine glands]] (Eccrine):** The secretory product is synthesized, packaged into membrane-bound vesicles, and released via [[exocytosis]] at the apical surface. The cell remains completely intact. This is the most common mode of secretion.
    *   *Examples:* Pancreatic acinar cells, eccrine sweat glands, [[salivary glands]].
*   **[[Apocrine glands]]:** The secretory product accumulates in the apical portion of the cell. This apical portion is then pinched off and shed along with the secretion, enclosed in a small amount of [[plasma membrane]] and [[cytoplasm]].
    *   *Examples:* Lactating mammary gland, ceruminous glands of the ear, and classically apocrine sweat glands (though some electron microscopy studies suggest these may technically utilize a merocrine mechanism, they remain categorized as apocrine traditionally).
*   **[[Holocrine glands]]:** The entire cell fills with the secretory product, undergoes programmed cell death (apoptosis), and completely disintegrates to release its contents into the duct.
    *   *Examples:* [[Sebaceous glands]] of the skin, Meibomian glands (tarsal glands) of the eyelid.

### Contractile Elements: Myoepithelial Cells

*   **Myoepithelial cells** (also known as basket cells) are specialized, star-shaped contractile cells located between the glandular epithelium and the basal lamina of the acini.
*   They contain actin filaments and [[myosin]].
*   **Function:** Upon contraction, they squeeze the secretory acini and ducts, facilitating the rapid expulsion of secretory products into the duct system.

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
