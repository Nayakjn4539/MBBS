---
status: pending
tags: []
subject: Pathology
topic: Diseases Of The Immune System
up: 161
---


# Systemic Sclerosis ([[Scleroderma]])

Systemic Sclerosis is a chronic autoimmune disease characterized by progressive [[fibrosis]] involving the skin, [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]], and other tissues. The term Scleroderma is ingrained in clinical medicine, but Systemic Sclerosis is preferred because the disease is defined by excessive fibrosis throughout the body, rather than being confined to the skin.

### Core Pathologic Triad
1. Chronic [[inflammation]] (thought to be the result of [[autoimmunity]]).
2. Widespread damage to small blood vessels (microvascular disease).
3. Progressive interstitial and perivascular fibrosis in the skin and multiple solid organs.

---

### Classification

Systemic Sclerosis exhibits significant clinical heterogeneity and is broadly classified into two major categories based on the extent of skin involvement and disease progression:

*   **Diffuse Scleroderma**: Characterized by widespread skin involvement at the onset of the disease. It displays rapid progression and early visceral involvement.
*   **Limited Scleroderma**: Characterized by skin involvement that is classically confined to the fingers, forearms, and face. Visceral involvement occurs late, giving it a relatively benign clinical course. It is heavily associated with [[Systemic Sclerosis|CREST syndrome]].

---

### Etiopathogenesis

The exact etiology remains unknown, but it is postulated that unknown external stimuli cause vascular abnormalities and immune activation in genetically susceptible individuals, both of which contribute to excessive fibrosis.

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of systemic sclerosis, showing unknown external stimuli triggering T- and B-cell activation as well as proliferative and obliterative vasculopathy (endothelial injury), which both converge to produce pro-fibrotic cytokines causing ischemia and widespread tissue fibrosis.

**1. Immune Mechanisms (Autoimmunity):**
*   Activated [[T cells]] (specifically Th2 cells) and [[macrophages]] infiltrate the affected tissues (e.g., skin).
*   These cells elaborate profibrotic [[Cytokines|cytokines]], notably Transforming Growth Factor-Î² (TGF-Î²), [[Interleukins|Interleukin-13]] (IL-13), and Platelet-Derived Growth Factor (PDGF).
*   These cytokines stimulate [[Scleroderma\|fibroblasts]] to transcribe genes encoding [[Alveolar-Capillary Membrane|collagen]] and other extracellular matrix proteins (e.g., fibronectin) resulting in progressive fibrosis.

**2. Vascular Mechanisms:**
*   Endothelial cell injury occurs due to cytotoxic damage from autoantibodies or immune complexes.
*   This results in the aggregation and activation of [[platelets]], which increases vascular permeability and further stimulates fibroblastic proliferation.
*   Repeated vascular injury leads to a proliferative and obliterative vasculopathy resulting in chronic [[Acute Limb ischemia|ischemia]].

---

### Laboratory Findings: Autoantibodies

The presence of specific autoantibodies provides critical diagnostic and prognostic information for the subclassification of the disease.

| Specificity of Autoantibody | Immunofluorescence Pattern | Clinical Association & Disease Features |
| :--- | :--- | :--- |
| **DNA topoisomerase 1** (Anti-Scl-70) | Diffuse | Diffuse skin disease, interstitial lung disease; Highly specific for Systemic Sclerosis. |
| **Centromeric proteins** (CENPs A, B, C) | Centromeric | Limited skin disease, ischemic digital loss, [[pulmonary hypertension]]; Characteristic of CREST syndrome. |
| **RNA polymerase III** | Nucleolar | Acute onset, scleroderma renal crisis, increased risk of cancer. |

---

### Morphologic Features

#### 1. Skin
*   **Early stage**: [[Edema]] and degeneration of collagen are seen. Small-sized [[blood vessels]] are occluded, and there is a perivascular infiltrate of mononuclear cells.
*   **Late stage**: The [[epidermis]] becomes thin and flat. The dermis is replaced by dense, compact collagen with a virtual absence of appendages (e.g., hair follicles). Dermal blood vessels exhibit hyaline thickening. Subcutaneous calcification may occur.
*   **Grossly**: Extensive subcutaneous fibrosis immobilizes the fingers, creating a claw-like flexion deformity. Loss of blood supply frequently leads to cutaneous ulcerations.

#### 2. Kidneys
*   Renal involvement is prominent in the walls of interlobular arteries, which develop changes resembling malignant hypertension.
*   Features include thickening of the tunica intima due to concentric proliferation of intimal cells and fibrinoid necrosis of the vessel wall.

#### 3. Gastrointestinal Tract
*   The muscularis of the alimentary tract, particularly the esophagus, becomes progressively atrophied and is replaced by fibrous tissue.

#### 4. Lungs
*   Diffuse pulmonary fibrosis leads to the contraction of lung substance.
*   Epithelium-lined honey-combed cysts of bronchioles are commonly observed.

#### 5. Cardiovascular and Skeletal Muscle
*   **Cardiac**: Interstitial myocardial fibrosis may result in [[heart failure]].
*   **Skeletal muscle**: Interstitium shows progressive fibrosis and degeneration of muscle fibers associated with inflammatory changes.
*   **Small arteries**: Show endarteritis due to intimal proliferation, functioning as the anatomical basis for [[Raynaud phenomenon]].

---

### Clinical Mnemonic

To remember the classic features of **Limited Scleroderma**, use the mnemonic **CREST**:
*   **C** = **Calcinosis** (subcutaneous calcium deposits)
*   **R** = **Raynaud phenomenon** (vasospasm of small arteries causing color changes in digits)
*   **E** = **Esophageal dysmotility** (due to atrophy and fibrosis of the muscularis)
*   **S** = **Sclerodactyly** (thickening and tightening of skin on the fingers and hands)
*   **T** = **Telangiectasia** (dilated capillaries forming red marks on the skin)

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
