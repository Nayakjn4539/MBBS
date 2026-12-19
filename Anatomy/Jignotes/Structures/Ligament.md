---
status: pending
tags: []
subject: Anatomy
topic: Structures
up: 34
---

# Ligament

### Structural Definition and Functions
A ligament is a tough, unyielding, yet flexible and pliant band of fibrous tissue that connects adjacent bones, forming an integral structural component of joints. 
*   **Mechanical Function:** They allow normal physiological movements to occur without resistance while strictly preventing abnormal or excessive movements. They are crucial agents in maintaining the overall stability at a joint.
*   **Sensory Function:** Rich sensory innervation makes them important reflex organs; stretching a ligament triggers protective reflex contraction of the associated muscles.

### Microscopic Anatomy (Histology)
Histologically, a ligament is classified under [[dense regular connective tissue]]. 
*   **Fibers:** It consists predominantly of tightly packed Type I collagen fibers. The collagen bundles run parallel to the direction of pull, though their arrangement is slightly less regular and organized than that seen in a [[tendon]]. 
*   **Cells:** Sparse fibroblasts are scattered between the thick collagen bundles. 
*   **Bone Attachment:** At the site of bony attachment, the collagen fibers of the ligament pierce the [[periosteum]] and embed directly into the extracellular bone matrix as Sharpey's fibers (perforating fibers), ensuring a rigid anchor.

> [!warning] Diagram Alert
> histological longitudinal section of a ligament showing parallel collagen bundles interspersed with fibroblasts

### Types of Ligaments
Ligaments are primarily divided into two functional and histological types:
1.  **Collagenous Ligaments:** The most common type, completely inextensible, appearing white due to the vast abundance of collagen fibers. Example: [[deltoid ligament]] of the ankle.
2.  **Elastic Ligaments:** Characterized by a high proportion of elastic fibers intermixed with collagen, making them stretchable and giving them a distinct yellowish appearance. Examples include the [[ligamentum nuchae]] and ligamentum flava of the vertebral column.

### Morphological Significance (Evolutionary Origin)
Morphologically, many intrinsic and extrinsic ligaments of the body are considered to be the degenerated tendons of related ancestral muscles. 

| **Ligament** | **Degenerated Tendon Origin** |
| :--- | :--- |
| **[[Tibial collateral ligament]]** (medial knee) | [[Adductor magnus]] muscle,, |
| **[[Fibular collateral ligament]]** (lateral knee) | [[Peroneus longus]] muscle, |

### Clinical Anatomy and Pathology
*   **Sprain:** An injury defined by the undue stretching and tearing of the fibers of a ligament. It causes severe pain and joint effusion, but radiographic imaging (X-rays) of the bones usually appears completely normal.
*   **Delayed Healing:** Inflammations and injuries to the ligaments are very painful due to their rich nerve supply, but the healing process is notoriously delayed because of the relatively poor blood supply typical of this connective tissue.
*   **Neuropathic joints (Charcot joints):** In diseases involving severe sensory neuropathy (such as [[tabes dorsalis]], [[syringomyelia]], and [[leprosy]]), the protective sensory reflex function of the ligaments is destroyed. Without this reflex, the joint loses its stabilizing mechanism, leading to painless, progressive, and severe joint destruction.

> **Mnemonic for distinguishing Connective Tissue Bands:**
> **L**igaments **L**ink **L**ike-to-**L**ike (Bone to Bone).
> **T**endons **T**ie **T**wo **T**ypes (Muscle to Bone).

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
