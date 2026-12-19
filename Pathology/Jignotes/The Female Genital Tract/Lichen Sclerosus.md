---
status: pending
tags: []
subject: Pathology
topic: The Female Genital Tract
up: 787
---


*(Note: The detailed pathological mechanisms, clinical features, and microscopic descriptions provided in this response include medical expertise from outside the provided sources. The given sources only categorize this entity under non-neoplastic epithelial disorders of the vulva and list it in the index as "Lichen sclerosis et atrophicus". Please independently verify the supplemental clinical information below.)*

# Lichen Sclerosus of the Female Genital Tract

### Overview and Definition
Lichen Sclerosus (previously known as Lichen Sclerosus et Atrophicus) is a chronic, non-neoplastic, inflammatory dermatosis that most frequently affects the anogenital region in females. It is a prominent cause of Vulvar Leukoplakia (white plaques) and can lead to significant anatomical distortion and morbidity if left untreated. 

### Epidemiology
*   **Age Distribution:** Bimodal peak. It predominantly affects [[Chronic Cystitis#Postmenopausal Women|postmenopausal women]], but there is a smaller secondary peak in prepubertal girls.
*   **Prevalence:** It is the most common non-neoplastic epithelial disorder of the [[vulva]].

### Aetiopathogenesis
The exact cause remains unknown, but it is considered multifactorial:
1.  **[[Autoimmunity]]:** Strongly associated with other [[autoimmune diseases]] (e.g., [[Hashimoto Thyroiditis|autoimmune thyroiditis]], pernicious anaemia, [[vitiligo]], and [[type 1 diabetes mellitus]]). Autoantibodies against extracellular matrix protein 1 (ECM-1) are frequently found.
2.  **Genetic Susceptibility:** Higher incidence in patients with specific HLA types (e.g., HLA-DQ7).
3.  **Hormonal Factors:** Often appears in states of low estrogen (prepubertal and postmenopausal phases).
4.  **Local Trauma:** May exhibit the [[Psoriasis|Koebner phenomenon]], where lesions develop at sites of friction or injury.

### Clinical Features
*   **Symptoms:** 
    *   Intense, intractable pruritus (itching) is the hallmark symptom.
    *   [[Dyspareunia]] (painful intercourse).
    *   Burning sensation and vulnerability to painful fissures.
*   **Signs:**
    *   Presents as smooth, white, parchment-like plaques ([[leukoplakia]]).
    *   The skin assumes a thinned out, wrinkled, "cigarette paper" appearance.
    *   Lesions classically form a Figure-of-eight distribution or "keyhole" pattern encircling the vulva and perianal region.
    *   Progressive disease can cause anatomical distortion: fusion of the labia minora, burying of the clitoris, and narrowing of the vaginal introitus.

### Gross Pathology (Macroscopy)
*   **Appearance:** Pale grey or parchment-white areas of mucosal thinning.
*   **Texture:** The affected tissue is firm, atrophic, and frequently demonstrates excoriations or fissures secondary to intense scratching.
*   **Architecture:** Obliteration of normal vulvar architecture, often blending the labia majora and labia minora into a flattened, pale surface.

### Histopathology (Microscopy)
The microscopic diagnosis of Lichen Sclerosus rests on a highly characteristic, layered appearance of the epithelium and underlying connective tissue. 

> [!warning] Diagram Alert
> Histological section of vulvar skin showing thin atrophic epidermis with hyperkeratosis over a broad zone of pink homogenous hyalinized dermal collagen overlying a deep band of lymphocytes

*   **[[Epidermis]]:**
    *   Marked epidermal atrophy (thinning of the epithelium).
    *   Loss or blunting of the rete ridges (the epidermal extensions into the dermis).
    *   Surface hyperkeratosis (thickening of the stratum corneum).
    *   Hydropic degeneration (vacuolization) of the basal cell layer.
*   **Dermis:**
    *   **Superficial Dermis:** Replaced by a broad, structureless, eosinophilic band of homogenized collagen (dermal hyalinization or sclerosis).
    *   **Mid-Dermis:** A dense, band-like infiltrate of chronic inflammatory cells (predominantly [[T-lymphocytes]]) lies immediately beneath the hyalinized zone. 

### Complications and Prognosis
*   **[[Squamous Cell Carcinoma]]:** Patients with Lichen Sclerosus have a slightly increased risk (approximately 1% to 5%) of developing Vulvar Squamous Cell Carcinoma. While LS itself is not a direct premalignant lesion, the chronic inflammation and cellular turnover create a susceptible environment for neoplastic transformation.
*   **Secondary Infection:** Scratching may lead to superimposed bacterial or fungal infections.

### Differential Diagnosis
The primary differential for vulvar white plaques is [[Squamous Cell Hyperplasia]] (formerly known as [[Lichen Simplex Chronicus]]), which is a reactive thickening of the skin due to chronic rubbing. 

| Feature | Lichen Sclerosus | Squamous Cell Hyperplasia |
| :--- | :--- | :--- |
| **Pathophysiology** | Autoimmune/Inflammatory | Reactive response to chronic scratching |
| **Gross Appearance** | Thin, white, parchment-like, atrophic | Thick, leathery, white plaques |
| **Epidermis** | Marked epidermal atrophy, loss of rete ridges | Acanthosis (thickening), prominent rete ridges |
| **Dermis** | Subepithelial hyalinization (sclerosis) | No sclerosis; dermal scarring may be present |
| **Inflammatory Band** | Located *below* the hyalinized zone | Mixed chronic infiltrate throughout upper dermis |

### Useful Mnemonic
To remember the core pathological features of Lichen Sclerosus, remember the word **LICHEN**:
*   **L** - **L**oss of rete ridges
*   **I** - **I**nflammatory band (lymphocytic infiltrate)
*   **C** - **C**igarette-paper appearance of skin
*   **H** - **H**yalinized subepithelial [[Alveolar-Capillary Membrane|collagen]]
*   **E** - **E**pidermal [[atrophy]]
*   **N** - **N**eoplasia risk (increased risk for Squamous Cell Carcinoma)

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
