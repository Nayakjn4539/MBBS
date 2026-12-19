---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 87
---

# Lymph Capillaries

### Microscopic Structure of Lymph Capillaries
*   **Origin and Shape:** Lymph capillaries begin as dilated, blind-ended tubes or sacs within the tissue spaces. They anastomose freely to form intricate, wide-meshed networks.
*   **Caliber:** They possess a wider and much less regular diameter compared to blood capillaries.
*   **Endothelial Lining:** They are lined by a single layer of endothelial cells possessing numerous transcytotic vesicles (pinocytosis) in their cytoplasm. 
*   **Junctions:** The adjacent endothelial cells are separated by gaps and lack tight junctions, forming a discontinuous endothelium.
*   **Basement Membrane:** The basal lamina (basement membrane) is either highly incomplete or entirely absent. 
*   **Supporting Cells:** Unlike blood capillaries, lymph capillaries lack associated pericytes.

> [!warning] Diagram Alert
> structural comparison between a blind-ended lymph capillary with overlapping endothelial cells and a continuous blood capillary

### Permeability and Function
*   **Coarse Drainage System:** Because of the gaps between endothelial cells and the absent basal lamina, lymph capillaries are highly permeable. 
*   **Macromolecular Transport:** They readily absorb and transport large colloidal proteins, particulate material, cell debris, and microorganisms that are too large to enter blood capillaries.
*   **Immune Pathway:** They provide a crucial transport pathway for leukocytes (such as [[lymphocytes]] and [[macrophages]]) migrating from tissues to regional [[lymph nodes]].
*   **Pressure Dynamics:** The fluid within them (colorless [[lymph]]) operates under relatively low pressure compared to blood.

### Specialized Lymph Capillaries: Lacteals
*   In the mucosa of the small intestine, the terminal, blind-ended lymphatic vessels within the intestinal villi are specifically known as lacteals.
*   **Function:** Their increased permeability allows for the direct absorption of large dietary lipid molecules packaged as [[chylomicrons]].
*   The fat-rich, milky-white lymph carried by lacteals is termed chyle.

### Distribution and Exceptions
Lymph capillaries are ubiquitous in most connective tissues of the body. However, they are notably **absent** in certain tissues and organs.

**Mnemonic to remember where Lymph Capillaries are ABSENT:**
**"A B C D E N N I S"**
*   **A**vascular structures (e.g., [[cartilage]], [[epidermis]])
*   **B**one marrow
*   **C**horoid and **C**ornea (Eye)
*   **D**ura mater / Meninges
*   **E**ar (internal)
*   **N**ervous tissue (CNS and PNS - brain, [[spinal cord]])
*   **N**ails
*   **I**ntegumentary appendages (Hair)
*   **S**plenic pulp 
*(Note: They are also extremely sparse in the endomysium of skeletal muscles and absent in the [[thymus]]).*

### Histological Comparison: Lymph Capillaries vs. Blood Capillaries

| Feature | Lymph Capillaries | Blood Capillaries |
| :--- | :--- | :--- |
| **Origin/End** | Blind-ended tubes (closed at the tip). | Tubular, joining arterioles at one end to venules at the other. |
| **Lumen/Caliber** | Wider and more irregular. | Narrower and highly regular. |
| **Wall Structure** | Thin endothelium with poorly developed or absent [[basement membrane]]; no pericytes. | Normal endothelium with a continuous, well-developed basement membrane and associated pericytes. |
| **Endothelial Junctions** | Open gaps; lacking tight junctions (discontinuous endothelium). | Usually joined by tight junctions (except in sinusoidal/fenestrated types). |
| **Content** | Colorless lymph (difficult to observe on routine H&E). | Reddish blood (contains erythrocytes, easily visible). |
| **Pressure** | Relatively low pressure. | Relatively high pressure. |
| **Permeability** | Highly permeable to large macromolecules, cells, and debris. | Selectively permeable; restricts large proteins. |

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
