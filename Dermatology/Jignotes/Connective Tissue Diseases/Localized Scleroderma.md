---
status: pending
tags: []
subject: Dermatology
topic: Connective Tissue Diseases
up: 152
---


# Localized Scleroderma ([[Localized Scleroderma|Morphea]])

### Disease Overview
Localized scleroderma, commonly known as morphea, is a relatively benign, well-circumscribed fibrosing disorder of the skin and/or subcutaneous tissue. Unlike [[systemic sclerosis]], it strictly lacks [[Raynaud's phenomenon]] and systemic organ involvement. 

### Etiology and Triggers
The exact etiology is unknown and is highly debated, but the disease process is linked to an autoimmune mechanism leading to dermal sclerosis. Lesions may appear spontaneously or be provoked by specific precipitating factors:
*   Mechanical injury or local trauma
*   [[Breast - Radiotherapy|Radiotherapy]]
*   BCG vaccination
*   Varicella zoster virus infection (Chickenpox)
*   Certain medications

### Clinical Evolution of Lesions
The morphological evolution of a typical morphea plaque progresses through distinct phases:
1.  **Early (Inflammatory) Phase:** Begins as a dull red, violaceous, or lilac-colored, swollen, non-pitting area. There is an associated localized loss of hair and diminished sweat response.
2.  **Advanced (Sclerotic) Phase:** The center assumes a yellowish-white or chalky hue, gradually becoming depressed and indurated. 
3.  **Late (Atrophic) Phase:** Presents as a typical "ivory white" central atrophic area surrounded by a circumscribed sclerotic plaque. The active periphery often retains a characteristic lilac halo (hyperpigmented and erythematous border).

> [!warning] Diagram Alert
> Clinical progression of a morphea plaque showing the early inflammatory violaceous phase transitioning into the late ivory-white sclerotic center with a lilac halo

### Classification of Morphea
Localized scleroderma encompasses a clinical spectrum based on the distribution and depth of the sclerotic plaques.

| Variant | Clinical Features | Common Sites |
| :--- | :--- | :--- |
| **Plaque morphea** | Most common. Circumscribed, indurated plaques with an active lilac halo and an ivory-white center. | Trunk, buttocks |
| **Guttate morphea** | Multiple, small, chalky-white, drop-like macules with minimal induration. | Trunk, proximal extremities |
| **[[Scleroderma\|Linear morphea]]** | Linear hyperpigmented, indurated bands. Can cause underlying [[Remodeling of Muscle#Muscle Atrophy\|muscle atrophy]] and bone growth restriction in children. | Limbs |
| **En coup de sabre** | A specific subtype of linear morphea presenting as a linear atrophic plaque resembling the "strike of a sword." Causes scarring alopecia and induration. | Frontoparietal scalp, face |
| **[[Localized Scleroderma\|Generalized morphea]]** | Widespread plaques involving a large body surface area. | Diffuse |
| **Morphea profundus** | Deep variant with primary involvement of the subcutaneous fat and fascia. | Deep tissues of limbs and trunk |

> [!warning] Diagram Alert
> En coup de sabre variant showing a linear band of alopecia and depressed induration on the frontoparietal scalp

### Histopathology
A single skin biopsy of a representative lesion (especially from the active border) is paramount to confirm the diagnosis and establish the nature of the tissue changes.

*   **Early/Edematous Stage:** 
    *   Mild perivascular and interstitial lymphocytic infiltrate in the dermis and subcutaneous fat.
*   **Late/Sclerotic Stage:** 
    *   Epidermal atrophy with flattening of the rete ridges.
    *   Thickened, closely packed, eosinophilic collagen bundles in the dermis.
    *   "Box-like appearance" of the dermis due to squared-off, dense dermal fibrosis.
    *   "Apparent pulling up of appendages" (the hair follicles and sweat glands appear abnormally high in the dermis due to replacement of subcutaneous fat by newly formed wavy collagen fibers).
    *   Loss of skin appendages.

### Differential Diagnosis
When evaluating localized scleroderma, it is crucial to differentiate it from other fibrosing or atrophic dermatoses.

| Feature | Morphea | Lichen sclerosus et atrophicus (LSA) |
| :--- | :--- | :--- |
| **Morphology** | Large, well-defined, indurated plaques with a lilac halo. | Discrete, small, ivory-white sclerotic plaques that may become confluent. |
| **Surface** | Smooth, bound-down, and shiny. | Often shows prominent follicular plugs (delling). |
| **Distribution** | Trunk, buttocks, limbs, face. | Predominantly anogenital region, but extragenital lesions occur. |

*Other differentials include:* Systemic sclerosis (ruled out by absence of Raynaud's phenomenon and systemic symptoms), Lupus panniculitis, and Anetoderma.

### Diagnostic Workup
*   **Clinical Evaluation:** Thorough history of predisposing factors and mapping of the morphological features.
*   **Skin biopsy:** Essential for histopathological confirmation.
*   **Antinuclear antibodies (ANA):** Only infrequently present or present in low titers; extensive internal workup is usually not required unless [[mixed connective tissue disease]] or systemic sclerosis is suspected.

### Mnemonic for Morphea
**MORPHEA**
*   **M** - Macules and sclerotic plaques
*   **O** - Organ involvement is absent (strictly cutaneous)
*   **R** - Radiotherapy and trauma are known triggers
*   **P** - Pulling up of skin appendages on biopsy
*   **H** - Halo (lilac-colored active border)
*   **E** - En coup de sabre (frontoparietal linear variant)
*   **A** - Atrophic ivory-white center

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
