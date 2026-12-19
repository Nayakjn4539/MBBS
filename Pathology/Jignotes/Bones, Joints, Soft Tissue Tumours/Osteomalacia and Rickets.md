---
status: pending
tags: []
subject: Pathology
topic: Bones, Joints, Soft Tissue Tumours
up: 949
---

# Osteomalacia and Rickets

*(Note: To provide a comprehensive and exam-ready response, some bridging pathophysiological details and clinical correlations below are drawn from general medical knowledge to supplement the provided sources.)*

# Metabolic Bone Diseases: [[Osteomalacia]] and [[Rickets]]

Rickets and osteomalacia are metabolic bone diseases characterized by defective matrix mineralization of the bone. They share the same fundamental pathogenesis but differ primarily based on the age of onset and the status of the epiphyseal growth plates.

### Definitions
*   **Rickets**: Occurs in growing children before the fusion of the epiphyseal plates. It is characterized by defective mineralization of the epiphyseal cartilage and newly formed osteoid matrix.
*   **Osteomalacia**: Occurs in adults after the closure of the epiphyseal plates. It is characterized by defective mineralization of newly formed [[osteoid]] during the normal process of bone remodeling.

---

### Etiology and Pathogenesis

The core defect in both conditions is a deficiency in [[calcium]] or [[phosphorus]] available for bone mineralization, most commonly driven by [[Vitamin D#Vitamin D Deficiency|Vitamin D deficiency]] or abnormal Vitamin D metabolism.

*   **Nutritional Deficiency:** Inadequate dietary intake of [[Vitamin D]], calcium, or lack of sunlight exposure.
*   **[[Renal Osteodystrophy]]:** Chronic renal failure leads to disordered Vitamin D metabolism (failure of the kidneys to convert Vitamin D to its active form) and [[secondary hyperparathyroidism]]. This often presents as mixed osteomalacia and osteitis fibrosa.
*   **Aluminium Toxicity:** Specifically implicated in causing pure osteomalacia in patients with [[chronic renal failure]] undergoing dialysis.
*   **Genetic/Inherited Disorders:** Examples include Vitamin D resistant rickets, which classically follows an X-linked dominant inheritance pattern.

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of Rickets and Osteomalacia, tracing from Vitamin D deficiency/renal failure to decreased serum calcium/phosphate, leading to the accumulation of unmineralized osteoid matrix

---

### Morphological and Clinical Features

#### 1. Rickets (in Children)
The growing skeleton is highly vulnerable to defective mineralization, leading to striking skeletal deformities. 

*   **Craniotabes**: The head and chest are subjected to great physical stresses. The softened occipital bones become flattened, and the parietal bones buckle inward under pressure. When the pressure is released, elastic recoil snaps the bones back into their original positions.
*   **Frontal Bossing**: Excess deposition of unmineralized osteoid produces a prominent, squared, box-like appearance of the head.
*   **Delayed Fontanelle Closure**: Specifically, delayed closure of the anterior fontanelle.
*   **Rachitic Rosary**: Overgrowth of cartilage and osteoid tissue at the costochondral junctions produces a classic beaded appearance along the ribs.
*   **Microscopy**: Characterized by widened osteoid seams that fail to calcify properly. This is classically seen in [[Vitamin D#Nutritional Rickets|nutritional rickets]] as well as renal rickets.

#### 2. Osteomalacia (in Adults)
Since the growth plates are closed, the gross deformities seen in rickets do not occur. 

*   **Osteopenia**: The overall bone tissue mass appears reduced on radiology, making the skeleton fragile and highly vulnerable to pathologic fractures and pain. 
*   **Microscopy**: The hallmark feature is an increased thickness of uncalcified osteoid seams lining the bony trabeculae. 
*   **Radiological Challenge**: It can be difficult to distinguish osteomalacia radiologically from other osteopenias such as [[osteoporosis]], [[osteogenesis imperfecta]], and [[multiple myeloma]].

---

### Contrasting Features of Rickets and Osteomalacia

| Feature | Rickets | Osteomalacia |
| :--- | :--- | :--- |
| **Age of Onset** | Children | Adults |
| **Epiphyseal Plates** | Open (Active growth) | Closed (Fused) |
| **Primary Defect** | Defective mineralization of epiphyseal cartilage & osteoid | Defective mineralization of newly formed osteoid |
| **Gross Deformities** | Craniotabes, frontal bossing, rachitic rosary | Subtle; mostly pathologic fractures and skeletal pain |
| **Microscopic Hallmark** | Disorganized growth plate, widened osteoid seams | Thickened, unmineralized osteoid seams |

---

### Quick Mnemonic for Rickets
To remember the classic clinical and morphological features of Rickets, use the mnemonic **FARC**:
*   **F** - **Frontal bossing** (squared appearance of the head)
*   **A** - **Anterior fontanelle** delayed closure
*   **R** - **Rachitic rosary** (prominent costochondral junctions)
*   **C** - **Craniotabes** (flattening of occipital bones and buckling of parietal bones)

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
