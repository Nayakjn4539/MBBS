---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 101
---

# Epidermis

### General Features of the Epidermis
The Epidermis is the superficial, outermost layer of the skin. It is derived from the Surface ectoderm and consists of a self-renewing Keratinized stratified squamous epithelium. 
*   **Vascularity:** The epidermis is entirely **avascular** and receives its nutrition and oxygen via diffusion from the underlying capillary beds in the [[Dermis]].
*   **Innervation:** Contains sparse free sensory nerve endings. 
*   **Turnover:** The population of [[Keratinocytes]] undergoes continuous renewal. It takes approximately 47 days for a keratinocyte to form, mature, and eventually desquamate from the surface.

> [!warning] Diagram Alert
> layers of the epidermis showing different strata and cell types

### Layers of the Epidermis
The epidermis is classically divided into five distinct layers (strata) based on the structural and functional maturation of Keratinocytes as they migrate from the base to the surface. 

*Mnemonic to remember layers from superficial to deep:* **C**ome, **L**et's **G**et **S**un **B**urned (**C**orneum, **L**ucidum, **G**ranulosum, **S**pinosum, **B**asale).

#### 1. Stratum Basale (Stratum Germinativum)
The deepest layer resting directly on the Basal lamina of the [[Basement membrane]].
*   **Structure:** Consists of a single layer of cuboidal to low columnar cells.
*   **Function:** Highly mitotically active; these cells act as Stem cells that continuously divide to replenish the epidermal layers. 
*   **Contents:** Contains [[Melanin]] pigments transferred from adjacent Melanocytes. Also contains [[Merkel cells]].
*   **Attachment:** Attached to the underlying Basal lamina via Hemidesmosomes.

#### 2. Stratum Spinosum (Prickle Cell Layer / Malpighian Layer)
Located just above the stratum basale and consists of several layers of polygonal cells.
*   **Structure:** Cells are held tightly together by numerous Desmosomes. 
*   **Artifactual Appearance:** During histological tissue processing, the cells tend to shrink, but remain tethered at the Desmosomes. This creates a "prickly" or spinous appearance.
*   **Node of Bizzozero:** A thickened zone of desmosomes visible on light microscopy.
*   **Contents:** Abundant Langerhans cells are located here. Cells begin to synthesize early Keratin filaments.

#### 3. Stratum Granulosum
A thin zone consisting of 1 to 5 layers of flattened, fusiform-shaped keratinocytes.
*   **Structure:** Cells contain numerous intensely basophilic Keratohyalin granules.
*   **Function:** Keratohyalin is the precursor to Filaggrin, a protein that facilitates the aggregation of keratin filaments. Cells also contain Membrane coating granules that release lipids to form a water-impermeable sealing barrier.

#### 4. Stratum Lucidum (Clear Layer)
A highly specialized layer **only present in thick skin** (e.g., palms and soles).
*   **Structure:** A homogenous, translucent, and highly eosinophilic (glassy pink) layer of flattened dead cells.
*   **Contents:** Cell boundaries are indistinct, and nuclei and organelles are no longer evident. The cells are filled with Eleidin, a clear intracellular protein derived from keratohyalin, which eventually converts to mature keratin.

#### 5. Stratum Corneum
The most superficial layer consisting of 15 to 20 layers of flattened, non-nucleated, dead squamous cells (squames).
*   **Structure:** The cells are entirely filled with cross-linked Keratin filaments.
*   **Function:** Protects deeper structures from mechanical trauma and acts as a barrier against infection. Extracellular lipids secreted from the granular layer act as a glue and make this layer highly water-impermeable.
*   **Desquamation:** The most superficial cells are constantly shed (exfoliated) and replaced by new cells from below.

### Cells of the Epidermis

| Cell Type | Origin | Epidermal Layer | Characteristic Features & Functions |
| :--- | :--- | :--- | :--- |
| **Keratinocytes** | Surface ectoderm | All layers (85% of total cells) | Predominant cell type; produces Keratin; forms the epidermal water barrier. |
| **Melanocytes** | Neural crest cells | Stratum basale | Star-shaped cells; synthesize Melanin in Premelanosomes from [[Tyrosine]] via the enzyme Tyrosinase. Melanin is packaged into Melanosomes and transferred to keratinocytes via cytocrine secretion to protect nuclear DNA from UV damage. |
| **Langerhans cells** | Bone marrow | Stratum spinosum | Antigen-presenting cells (APC); phagocytose bacteria and present antigens to T-lymphocytes. Contain characteristic tennis-racket-shaped Birbeck granules (Langerhans bodies) on EM. |
| **Merkel cells** | Epidermal / Neural crest (debated) | Stratum basale | Sensory [[Mechanoreceptors]] responding to sustained touch/pressure (essential for reading Braille); associated with free sensory nerve endings. |

### Thick Skin vs. Thin Skin
The classification of skin is based entirely on the thickness of the Epidermis, specifically the Stratum corneum.

| Feature | Thick Skin (Glabrous) | Thin Skin (Hairy) |
| :--- | :--- | :--- |
| **Epidermal Thickness** | Very thick (0.6 – 4.5 mm) | Thin (0.01 – 0.15 mm) |
| **Stratum Lucidum** | Present | Absent |
| **Stratum Corneum** | Exceptionally thick | Thin |
| **Hair Follicles** | Absent | Present |
| **[[Sebaceous Glands]]** | Absent | Present |
| **[[Sweat Glands]]** | Numerous | Few |
| **Location** | Palms of the hands, soles of the feet | Covers the rest of the body |

### Clinical Anatomy & Pathology

*   **[[Psoriasis]]:** A chronic inflammatory skin disorder presenting with silvery-white scales. It is caused by a hyper-proliferative state where the rapid turnover of Keratinocytes occurs in ~8-10 days instead of the normal 47 days.
*   **[[Basal Cell Carcinoma]]:** The most common skin cancer, arising from the cells of the Stratum basale. It frequently occurs on sun-exposed hairy skin (like the face), presents as painless elevations, and rarely metastasizes.
*   **[[Squamous Cell Carcinoma]] (Epidermoid Carcinoma):** A malignant tumor arising from the squamous cells of the Stratum spinosum. Common in older individuals on sun-exposed areas (ears, back of hands, scalp).
*   **[[Albinism]]:** An inborn error of metabolism where Melanocytes are present but incapable of synthesizing melanin due to the genetic absence of the enzyme Tyrosinase.
*   **[[Vitiligo]]:** An autoimmune disorder characterized by the targeted destruction and degeneration of existing Melanocytes, resulting in patchy depigmentation of the skin. 
*   **[[Merkel Cell Carcinoma]]:** A rare, highly aggressive skin cancer arising from Merkel cells, typically presenting as a rapidly growing nodule on sun-exposed sites.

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
