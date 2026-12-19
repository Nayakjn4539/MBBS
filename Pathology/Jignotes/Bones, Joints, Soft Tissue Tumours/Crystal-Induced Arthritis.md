---
status: pending
tags: []
subject: Pathology
topic: Bones, Joints, Soft Tissue Tumours
up: 979
---

# Crystal-Induced Arthritis

Crystal-induced arthritis is a group of joint disorders characterized by the deposition of pathogenic crystals within the synovial fluid and periarticular tissues. This crystal deposition triggers an acute to chronic inflammatory response, leading to joint pain, swelling, and eventual destruction of the articular cartilage and bone. The two major prototypes evaluated via synovial fluid analysis are [[Gout and Hyperuricemia|Gout]] and [[Pseudogout]].

> [!warning] Diagram Alert
> Flowchart detailing the pathogenesis of crystal-induced arthritis, from crystal deposition in the synovial fluid to macrophage engulfment, release of inflammatory cytokines, and subsequent cartilage degradation.

### 1. Gout

Gout is an inflammatory joint disease caused by the precipitation and deposition of monosodium urate crystals in the joint spaces and surrounding soft tissues.

#### Etiopathogenesis
*   **Metabolic Derangement:** It is primarily associated with hyperuricemia.
*   **Systemic Effects:** High levels of [[Uric Acid Synthesis Inhibitors|uric acid]] not only deposit in joints but can also precipitate in the [[kidney]], potentially leading to [[Acute renal failure|renal failure]] and the formation of uric acid stones.

#### Morphological and Microscopic Features
*   **Synovial Fluid Analysis:** Microscopic examination of the synovial fluid reveals characteristic needle-shaped crystals.
*   **Polarizing Microscopy:** These crystals exhibit negative birefringence.
*   **Histopathology of Lesions:**
    *   **Tophi Formation:** Chronic accumulation of crystals forms mass-like tissue deposits known as tophi.
    *   **Cellular Reaction:** The presence of urate crystals elicits a granulomatous inflammatory response. The crystals are typically surrounded by foreign body giant cells. 

### 2. Pseudogout

Pseudogout is an inflammatory arthritis that clinically mimics Gout but is caused by a completely different crystal composition.

#### Etiopathogenesis
*   The disease is caused by the intra-articular deposition of calcium pyrophosphate dihydrate crystals.

#### Morphological and Microscopic Features
*   **Synovial Fluid Analysis:** Examination of the synovial fluid reveals rhomboid-shaped crystals.
*   **Polarizing Microscopy:** In stark contrast to Gout, these crystals exhibit positive birefringence when viewed under polarized light.

---

### Comparative Features of Gout and Pseudogout

| Feature | Gout | Pseudogout |
| :--- | :--- | :--- |
| **Crystal Composition** | Monosodium urate crystals | Calcium pyrophosphate dihydrate crystals |
| **Crystal Shape** | Needle-shaped | Rhomboid-shaped |
| **Birefringence** | Negative birefringence | Positive birefringence |
| **Associated Findings** | Hyperuricemia, Tophi, Foreign body giant cells, Uric acid stones | Deposition of basic calcium phosphate |

> [!warning] Diagram Alert
> Microscopic illustration comparing the needle-shaped, negatively birefringent crystals of Gout side-by-side with the rhomboid-shaped, positively birefringent crystals of Pseudogout under polarized light.

### 💡 Mnemonics for Quick Recall

To easily remember the synovial fluid findings of these two common crystal arthropathies for your exams:

*   **G**out = **N**egative & **N**eedle-shaped (**GNN** $\rightarrow$ "*Gout Needs Needles*")
*   **P**seudogout = **P**ositive & **P**olygonal/Rhomboid (**PPP** $\rightarrow$ "*Pseudogout is Positive and Polygonal*")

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
