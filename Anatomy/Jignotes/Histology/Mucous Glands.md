---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 62
---

# Mucous Glands

Mucous glands are exocrine glands responsible for secreting a thick, viscous mucoid fluid. This secretion is rich in mucins (complex glycoproteins) that function to lubricate, protect, and moisturize various epithelial surfaces throughout the body. 

#### Histological Features of Mucous Acini
The functional secretory unit of a multicellular mucous gland is the mucous acinus (plural: acini). Under light microscopy, they exhibit several distinct identifying characteristics:

*   **Cell Shape and Size:** The acini are lined by large pyramidal cells or simple columnar epithelial cells. Overall, mucous acini are larger in size compared to serous acini.
*   **Nucleus:** The nucleus is characteristically flat, elongated, and strictly basally located (pushed against the basement membrane by the accumulation of secretory products).
*   **Cytoplasm:** The cytoplasm appears foamy, pale, or completely "empty" on routine H&E staining. This is because the water-soluble mucinogen granules are washed out during standard tissue processing. 
*   **Lumen:** The central lumen of a mucous acinus is significantly wider than that of a serous acinus.
*   **Associated Cells:** Contractile myoepithelial cells (basket cells) surround the individual acini, lying between the epithelium and the basal lamina, to aid in the expulsion of the thick mucus.

> [!warning] Diagram Alert
> schematic drawing showing a mucous acinus with wide lumen, pale foamy cytoplasm, and flattened basal nuclei compared alongside a serous acinus

#### Staining Characteristics
Because standard H&E staining leaves mucous cells looking empty, special stains are utilized to highlight the mucus content:
*   **Periodic acid-Schiff (PAS) stain:** The carbohydrate-rich mucins react strongly, taking on a dark magenta or deep purple color.
*   **Mucicarmine stain:** Specifically stains mucin a deep red color. 

#### Examples and Locations of Mucous Glands
Mucous-secreting cells can exist as individual cells or complex multicellular glands:

1.  **Unicellular Glands ([[Goblet Cells]]):** 
    *   Scattered throughout the epithelial lining of the respiratory and gastrointestinal tracts. 
    *   They have a classic cup-like apical portion filled with mucus and a narrow basal stem containing the nucleus.
2.  **Major Salivary Glands:** 
    *   **[[Sublingual gland]]:** A predominantly mucous gland contributing to about 10% of total salivary volume. Its duct system differs from others; intercalated ducts are very short or entirely absent, while nonstriated intralobular excretory ducts are common.
    *   **[[Submandibular gland]]:** A mixed salivary gland that contains both serous and mucous acini. The mucous acini are often capped by crescent-shaped clusters of serous cells known as serous demilunes (demilunes of Giannuzzi). *Note: Recent rapid-freezing studies suggest serous demilunes may actually be a preparation artifact caused by the swelling of mucous cells during traditional fixation*.
3.  **Gastrointestinal Tract:**
    *   **Esophageal glands:** Present in the submucosa, producing mucus to protect the esophagus.
    *   **Gastric mucous neck cells & Surface mucous cells:** Produce protective mucus layers in the stomach. 
    *   **[[Brunner's glands]]:** Located in the submucosa of the duodenum, secreting alkaline mucus to neutralize stomach acid.

#### Comparison: Mucous vs. Serous Cells
Understanding the difference between mucous and serous glands is a classic high-yield exam topic.

| Feature | Mucous Cells | Serous Cells |
| :--- | :--- | :--- |
| **Cell Size** | Large pyramidal cells | Small pyramidal cells |
| **Nucleus** | Flat, elongated, and basally compressed | Rounded, centrally or basally placed |
| **Cytoplasm (H&E)** | Pale, foamy, or empty appearance | Basal basophilia (blue) & apical eosinophilia (pink) |
| **Lumen Size** | Wider | Narrow |
| **Secretory Product** | Thick, viscous, mucinogen granules | Thin, watery, enzyme-rich zymogen granules |

> **Mnemonic for Mucous vs. Serous Cells:**
> **M**ucous cells are **M**assive (larger), have **M**ashed (flat) nuclei, and stain **M**agenta on PAS.
> **S**erous cells are **S**maller, have **S**pherical nuclei, and contain **S**tained (dark/basophilic) cytoplasm.

#### Clinical Applications
*   **[[Mucocele]] & Ranula:** Trauma or blockage to a mucous salivary gland duct (especially the sublingual gland) can lead to the extravasation and pooling of mucus in the surrounding tissue. When this occurs in the floor of the mouth, it is specifically termed a ranula.
*   **[[Sialolithiasis]]:** Due to the highly viscous nature of the secretions, mixed or mucous glands are susceptible to the formation of salivary stones (calculi), which can painfully obstruct the ducts.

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
