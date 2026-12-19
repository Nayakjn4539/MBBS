---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 105
---

# Submandibular Gland Histology

The [[submandibular gland]] is a major, paired, mixed salivary gland located in the [[digastric triangle]] (submandibular fossa) of the neck. It is a compound tubuloalveolar gland that produces both serous and mucous secretions, though it is predominantly composed of serous acini.

> [!warning] Diagram Alert
> Schematic and histological section of the submandibular gland showing mixed acini, serous demilunes, and the duct system

#### Capsule and Stroma
*   **Connective Tissue Capsule**: The gland is enclosed by a well-defined capsule formed by the splitting of the investing layer of the deep cervical fascia.
*   **Connective Tissue Septa**: Fibrous septa extend inward from the capsule, dividing the glandular parenchyma into discrete lobes and lobules. 
*   **Stromal Contents**: The septa house the larger excretory ducts, [[blood vessels]], autonomic nerve fibers, lymphatics, and scattered adipocytes (fat cells).

#### Secretory Parenchyma
The functional secretory units (acini) of the submandibular gland are arranged in three forms:

**1. Serous Acini (Predominant)**
*   Composed of pyramidal-shaped serous cells surrounding a very narrow central lumen.
*   **Nucleus**: Spherical and basally located.
*   **Cytoplasm**: Exhibits strong **basal basophilia** (due to abundant rough endoplasmic reticulum for protein synthesis) and **apical eosinophilia** (due to the accumulation of enzyme-rich zymogen granules).
*   Produces a thin, watery, enzyme-rich secretion (primary source of salivary amylase and lysozyme).

**2. Mucous Acini**
*   Typically tubular or tubuloalveolar in shape, with a noticeably wider lumen than serous acini.
*   **Nucleus**: Flattened and compressed against the basal cell membrane.
*   **Cytoplasm**: Contains large amounts of mucinogen granules. Because mucin is washed away during routine tissue processing, the cytoplasm appears pale, empty, or "foamy" on standard H&E staining. 
*   Stains strongly positive with periodic acid–Schiff (PAS) stain due to high carbohydrate content.

**3. Mixed Acini and Serous Demilunes**
*   Many mucous acini are capped by a crescent-shaped cluster of serous cells called serous demilunes (or demilunes of Giannuzzi).
*   These serous cells secrete their watery fluid into the main lumen via fine intercellular canaliculi passing between the mucous cells.
*   *Modern Histological Concept*: Studies using rapid freezing methods have revealed that serous demilunes are actually a preparation artifact. During conventional routine fixation, the mucous cells swell significantly, squeezing the adjacent serous cells outward into a crescent shape. In vivo, both cell types align continuously around a common lumen.

#### Myoepithelial Cells (Basket Cells)
*   Stellate-shaped contractile cells situated between the basal lamina and the basal plasma membrane of the secretory acini and initial ducts.
*   Contain actin filaments and [[myosin]].
*   **Function**: Contraction gently squeezes the acini to help expel the viscous salivary secretions into the duct system.

#### Duct System
The intralobular and interlobular duct system modifies and transports the saliva into the [[oral cavity]]. 
*   **Intercalated Ducts**: The initial segment draining the acini. Lined by simple low cuboidal epithelium. They are notably shorter and fewer in the submandibular gland compared to the parotid gland.
*   **Striated Ducts**: Lined by [[simple columnar epithelium]]. The cells feature prominent **basal infoldings** of the plasma membrane intertwined with numerous longitudinally aligned mitochondria, giving a characteristic "striated" appearance at the base on H&E staining. They actively modify saliva by reabsorbing $Na^+$ and secreting $K^+$ and $HCO_3^-$.
*   **Excretory Ducts (Interlobular and Lobar)**: Travel within the connective tissue septa. The epithelium gradually transitions from simple columnar to [[stratified cuboidal epithelium]], and eventually to [[stratified columnar epithelium]]. 
*   The main excretory duct is the **submandibular duct** (Wharton's duct), which opens into the floor of the oral cavity at the sublingual papilla.

> [!warning] Diagram Alert
> Flowchart tracing the path of saliva from the Acinus -> Intercalated Duct -> Striated Duct -> Interlobular Duct -> Main Submandibular Duct

#### Histological Comparison of Secretory Cells and Acini

| Feature | Serous Cells / Acini | Mucous Cells / Acini |
| :--- | :--- | :--- |
| **Cell Shape** | Small pyramidal | Large pyramidal to columnar |
| **Nucleus** | Spherical, centrally or basally placed | Flattened, compressed against the basement membrane |
| **H&E Staining** | Darkly stained (basal basophilia, apical eosinophilia) | Pale, empty, or "foamy" appearance |
| **Secretory Granules** | Zymogen granules (protein-rich) | Mucinogen granules (carbohydrate-rich) |
| **Lumen Size** | Narrow and indistinct | Wider and more apparent |
| **Acini Structure** | Spherical (acinar) | Often tubular or tubuloalveolar |

#### Applied Anatomy & Clinical Correlation

*   **[[Sialolithiasis]] (Salivary Stones)**: The submandibular gland is the most common site for salivary calculi. This high susceptibility is due to two factors: its mixed secretions are highly viscous (high mucin content), and the submandibular duct travels upwards against gravity to reach the oral cavity, leading to relative salivary stasis.
*   **Chronic Obstructive Sialadenitis**: Obstruction by a stone leads to retrograde swelling, gland inflammation, and eventual atrophy of the acini with fibrotic replacement.
*   **Chronic Sclerosing Sialadenitis (Küttner Tumor)**: A benign, chronic inflammatory condition presenting as a hard, indurated mass that clinically mimics a salivary gland neoplasm. 

> **Mnemonic for the Duct System pathway**:
> **I** **S**ee **E**xcretions
> **I**ntercalated duct $\rightarrow$ **S**triated duct $\rightarrow$ **E**xcretory duct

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
