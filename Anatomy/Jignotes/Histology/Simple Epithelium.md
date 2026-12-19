---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 45
---

# Simple Epithelium

### General Features of Simple Epithelium

Simple epithelium consists of a single layer of tightly adhered cells that rest continuously on a basal lamina or [[basement membrane]]. Because it is composed of only one layer of cells, it is primarily involved in processes where rapid diffusion, absorption, filtration, or secretion is required, rather than providing heavy mechanical protection. 

> [!warning] Diagram Alert
> diagram illustrating the classification of simple epithelial tissues based on cell shape, displaying squamous, cuboidal, columnar, and pseudostratified types resting on a basement membrane

---

### Classification of Simple Epithelium

Based on the shape of the cells facing the free (apical) surface, simple epithelium is classified into four distinct types.

#### 1. Simple Squamous Epithelium
*   **Structure:** Composed of a single layer of flattened (squamous) polygonal cells with a very thin layer of eosinophilic cytoplasm. 
*   **Nuclei:** The nuclei are elongated, flat, and centrally located, often producing a characteristic bulging on the cell surface. When viewed from the top, the cells appear irregular or polygonal; in cross-section, they resemble a "half-fried egg".
*   **Functions:** Facilitates rapid transport of substances, diffusion of gases, and filtration of fluids.
*   **Key Locations:**
    *   Lining of lung [[alveoli]].
    *   Endothelium (lining of blood vessels, lymphatic vessels, and the endocardium of the heart).
    *   Mesothelium (lining of serous cavities such as the pericardium, peritoneum, and pleura).
    *   Parietal layer of Bowman's capsule and the thin segment of the [[loop of Henle]] in the kidney.

#### 2. Simple Cuboidal Epithelium
*   **Structure:** Consists of a single layer of cuboidal cells where cell height and width are approximately equal. 
*   **Nuclei:** Nuclei are rounded and centrally placed. Because the cells have equal dimensions, the nuclei align perfectly in a single row.
*   **Functions:** Primarily involved in transport (absorption and excretion), synthesis, and secretion of substances.
*   **Key Locations:**
    *   Lining of thyroid follicles.
    *   Smaller ducts of [[exocrine glands]].
    *   Germinal epithelium covering the ovary.
    *   Choroid plexuses (responsible for producing cerebrospinal fluid).
    *   Inner surface of the lens of the eyeball and the pigmented cell layer of the [[retina]].
    *   [[Distal convoluted tubule]] of the kidney.

#### 3. Simple Columnar Epithelium
*   **Structure:** Made up of a single layer of tall cells where the height is significantly greater than the width. The cells possess abundant cytoplasm rich in organelles required for synthesis and storage. 
*   **Nuclei:** Oval or elongated nuclei that are typically basally placed and aligned at the same level across the tissue.
*   **Staining Characteristics:** May exhibit *apical eosinophilia* due to well-developed Golgi apparatus and secretory granules, or *basal basophilia* due to abundant rough endoplasmic reticulum.
*   **Surface Modifications:**
    *   *Cilia:* Hair-like projections for propulsion (e.g., forming simple ciliated columnar epithelium).
    *   *[[Microvilli]]:* Projections that increase surface area for absorption, presenting as a striated border or brush border.
*   **Functions:** Highly active in secretion (e.g., enzymes, mucus) and absorption (e.g., nutrients). Cilia help propel mucus or ova, while microvilli massively increase the absorptive surface area.
*   **Key Locations:**
    *   **Non-ciliated:** Lining of the [[stomach]], small and large intestine, and gallbladder.
    *   **Ciliated:** Lining of the [[fallopian tube]], central canal of the spinal cord, ventricles of the brain, and portions of the respiratory tract.

#### 4. Pseudostratified Epithelium
*   **Structure:** This is a "falsely stratified" tissue. It consists of a single layer of cells that all rest on the basal lamina, but not all cells reach the free apical surface. 
*   **Nuclei:** Because the cells are of varying heights (small cuboidal basal stem cells vs. tall mature columnar cells), their nuclei lie at different levels, creating the illusion of 2 to 3 rows of nuclei (stratification).
*   **Surface Modifications:** Commonly possesses cilia or stereocilia (unusually long, immotile microvilli). Frequently interspersed with mucus-secreting [[goblet cells]].
*   **Functions:** Protection of underlying structures, propulsion of mucus via ciliary beating, and fluid absorption via stereocilia.
*   **Key Locations:**
    *   **Ciliated:** Major airways of the respiratory tract (ciliated pseudostratified columnar epithelium with goblet cells).
    *   **With Stereocilia:** Male reproductive tract, specifically the [[epididymis]].
    *   **Non-ciliated:** Auditory tube, ductus deferens, membranous and penile portions of the male urethra.

---

### Comparative Summary of Simple Epithelia

| Feature | Simple Squamous | Simple Cuboidal | Simple Columnar | Pseudostratified |
| :--- | :--- | :--- | :--- | :--- |
| **Cell Shape** | Flattened, scale-like | Box-like, equal height and width | Tall, column-like | Irregular heights, all touch basement membrane |
| **Nucleus** | Flat, elongated, centrally placed | Round, centrally placed | Oval, basally placed | Oval/round, seen at multiple levels |
| **Primary Function** | Diffusion, filtration, rapid transport | Secretion, absorption | Absorption, protection, secretion | Protection, secretion, ciliary movement |
| **Classic Example** | Alveoli, Endothelium | Thyroid follicles | Intestinal lining | Respiratory tract lining |

---

### Easy-to-Remember Mnemonics

*   **Simple Squamous Locations:** **BLEM** 
    **B**owman's capsule, **L**ungs (alveoli), **E**ndothelium (vessels), **M**esothelium (serous cavities)
*   **Simple Cuboidal Locations:** **TOP** Ducts
    **T**hyroid follicles, **O**vary (germinal epithelium), **P**lexus (choroid), and small **Ducts**
*   **Simple Columnar Locations:** **GIS** (Gastro-Intestinal System)
    **G**allbladder, **I**ntestine, **S**tomach
*   **Pseudostratified Locations:** **RED**
    **R**espiratory tract, **E**pididymis, **D**uctus deferens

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
