---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 219
---

# Development of Tooth

The development of the [[teeth]] is a classic example of an epithelial-mesenchymal interaction. The teeth are formed from two primary embryonic tissues: the ectoderm (which forms the enamel) and the neural crest-derived [[mesenchyme]] (which forms the dentine, cementum, dental pulp, and periodontal ligament). 

### The 5 Stages of Tooth Development

The formation of the deciduous teeth (milk teeth) begins around the 6th week of intrauterine life and progresses through five distinct morphological stages. 

**Mnemonic to remember the stages:** **D**umb **B**ears **C**atch **B**ad **A**pples
(*D*ental lamina, *B*ud, *C*ap, *B*ell, *A*pposition)

#### 1. Stage of Dental Lamina
*   By the 6th week of development, the ectoderm overlying the convex border of the developing alveolar process of the jaws becomes thickened.
*   This thickened epithelium projects downwards into the underlying mesoderm to form a continuous, U-shaped band called the dental lamina.

#### 2. Bud Stage
*   The dental lamina develops localized centers of proliferation. 
*   Ten spherical epithelial swellings (five on each side) sprout into the underlying mesenchyme of each jaw. 
*   These swellings are known as tooth buds or enamel organs. 

#### 3. Cap Stage
*   As the enamel organ grows deeper into the mesenchyme, its lower border invaginates, causing the structure to assume a cup or cap shape.
*   The concavity of the cap is filled by a condensed mass of neural crest-derived mesenchyme called the dental papilla. 
*   The combined structure of the enamel organ and the dental papilla is known as the tooth germ. 
*   The innermost cells of the enamel organ lining the dental papilla become tall and columnar, differentiating into ameloblasts. 
*   A transient signaling center called the enamel knot appears at the tip of the tooth bud, directing cuspal morphogenesis.

#### 4. Bell Stage
*   The invagination deepens, and the developing tooth takes on the appearance of a bell.
*   The mesenchymal cells of the dental papilla that lie immediately adjacent to the ameloblasts arrange themselves into an epithelium-like layer called odontoblasts. 
*   A distinct [[basement membrane]] separates the ameloblasts from the odontoblasts. 
*   The remaining mesenchymal cells in the core of the dental papilla form the dental pulp.

#### 5. Apposition Stage (Crown Formation)
*   This stage involves the active deposition of hard dental tissues, similar to osteogenesis.
*   **Enamel formation:** The ameloblasts lay down enamel on the superficial (outer) surface of the basement membrane. 
*   **Dentine formation:** The odontoblasts lay down dentine on the deep (inner) surface. The newly formed, unmineralized dentine is called predentine.
*   As layer after layer of enamel and dentine are deposited, the ameloblasts and odontoblasts move progressively further apart. 
*   Once the enamel is fully formed, the ameloblasts degenerate and disappear, leaving behind a thin protective dental cuticle over the enamel. The odontoblasts, however, remain active throughout the life of the tooth, continuously separating the dentine from the dental pulp.

> [!warning] Diagram Alert
> Flowchart illustrating the 5 sequential stages of tooth development from the dental lamina to the apposition of enamel and dentine

### Development of the Root
Root development begins after the crown is largely formed and is responsible for establishing the tooth's anchorage.
*   The root is established by the continued downward growth of the tooth germ into the underlying mesenchyme.
*   Unlike the crown, the root region lacks ameloblasts, meaning no enamel is formed here.
*   The odontoblasts continue to lay down dentine, which progressively narrows the pulp space until it becomes a narrow root canal, allowing only the passage of nerves and blood vessels.
*   The outer surface of the root dentine is covered by mesenchymal cells that differentiate into cementoblasts.
*   These cementoblasts deposit a dense, bone-like layer called cementum over the root.
*   Peripheral to the cementum, other mesenchymal cells condense to form the dense fibrous periodontal ligament, which firmly anchors the root to the bony socket of the alveolar process.

### Eruption of Teeth
*   Tooth eruption is mechanically driven by the major development and elongation of the tooth root.
*   As the root lengthens, it pushes the crown upward through the overlying oral mucosa into the oral cavity.
*   The ages at which teeth erupt vary considerably, but deciduous teeth generally erupt between 6 to 24 months of age, while permanent teeth erupt from the 6th year to 25 years of age.

### Development of Permanent Teeth
*   The permanent teeth begin forming well before birth. 
*   The dental lamina gives off a series of secondary buds on the medial (lingual) side of each developing deciduous tooth.
*   These secondary buds undergo the same 5 stages of development to form the enamel organs of the permanent incisors, canines, and premolars.
*   The permanent molars do not have deciduous predecessors. Their enamel organs arise from a backward (posterior) extension of the dental lamina beyond the region of the last milk tooth.

### Molecular Regulation of Tooth Development
Tooth development relies on highly coordinated epithelial-mesenchymal interactions.
*   **Patterning:** HOX genes expressed in the mesenchyme determine tooth patterning (from incisors to molars).
*   **Differentiation:** Initial bud stage differentiation is driven by the epithelium, but subsequent development is driven by the mesenchyme.
*   **Signaling Center:** The enamel knot acts as the primary organizer, expressing transcription factors and signaling molecules like *FGF4*, *BMP2*, *BMP4*, and *SHH*, which regulate the outgrowth of cusps and cell apoptosis.

### Summary of Tissue Derivatives in Tooth Development

| Embryonic Source | Differentiated Cell | Tooth Structure Formed |
| :--- | :--- | :--- |
| **Ectoderm** | Ameloblasts | Enamel |
| **Neural Crest Mesenchyme** | Odontoblasts | Dentine |
| **Mesenchyme** | Cementoblasts | Cementum |
| **Mesenchyme** | Fibroblasts | Periodontal ligament |
| **Neural Crest Mesenchyme** | Undifferentiated cells | Dental pulp |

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
