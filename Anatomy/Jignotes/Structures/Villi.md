---
status: pending
tags: []
subject: Anatomy
topic: Structures
up: 43
---

# Villi

### Intestinal Villi

Intestinal villi are finger-like or leaf-like projections of the mucosa that extend into the lumen of the small intestine. Their primary function is to vastly increase the mucosal surface area for the absorption of nutrients. Note that villi are completely absent in the large intestine (colon) and vermiform appendix.

**Microscopic Structure of Intestinal Villi**
*   **Lining Epithelium:** Villi are lined by [[simple columnar epithelium]] containing enterocytes (absorptive cells) and [[goblet cells]] (mucus-secreting cells). The apical surface of the enterocytes features a striated border made of numerous [[microvilli]].
*   **Central Core:** The core of each villus is an extension of the lamina propria.
*   **Contents of the Core:**
    *   **Vascular Supply:** A rich network of fenestrated capillaries for absorbing carbohydrates and amino acids.
    *   **Lacteals:** A central, blind-ended lymphatic vessel called a lacteal that absorbs dietary lipids (chylomicrons).
    *   **Smooth Muscle Cells:** Smooth muscle fibers extending from the muscularis mucosae allow the villus to contract, facilitating the movement of lymph out of the lacteal.

**Regional Variations in the Small Intestine**
The shape and density of the villi change progressively along the length of the small intestine:

| Region | Shape and Features of Villi | Goblet Cell Density |
| :--- | :--- | :--- |
| **Duodenum** | Leaf-like, broad, tall, and highly numerous. | Fewer. |
| **Jejunum** | Tongue-shaped, shorter, and narrower than in the duodenum. | Moderate. |
| **Ileum** | Thin, slender, and finger-shaped. | Most numerous. |

> [!warning] Diagram Alert
> cross-section of the small intestine demonstrating the structure of an intestinal villus with its central lacteal, fenestrated capillaries, and lining epithelium

---

### Chorionic Villi (Placental Villi)

Chorionic villi form the fetal component of the [[placenta]]. They project outward into the intervillous space, which is filled with maternal blood, allowing for the critical exchange of gases, nutrients, and waste products without the mixing of maternal and fetal blood.

**Stages of Chorionic Villi Development**
The development of chorionic villi progresses through three distinct structural stages:
1.  **Primary Villi:** Consist of a solid central core of cytotrophoblast cells surrounded by an outer layer of syncytiotrophoblast.
2.  **Secondary Villi:** A central core of extraembryonic mesoderm grows into the primary villi. They are now composed of a mesodermal core, surrounded by an intermediate layer of cytotrophoblast, and an outer layer of syncytiotrophoblast.
3.  **Tertiary Villi:** The defining feature is the development of fetal blood vessels (capillaries) within the central core of extraembryonic mesoderm. The outer layers remain the cytotrophoblast and syncytiotrophoblast.

**Cellular Components of Mature Villi**
*   **Syncytiotrophoblast:** A continuous, multinucleated protoplasmic mass forming the outermost layer in direct contact with maternal blood. In some regions, their nuclei cluster together to form syncytial knots.
*   **Cytotrophoblast:** An inner, mononuclear cell layer (Langhans cells) that becomes sparse as the pregnancy advances.
*   **Hofbauer Cells:** Specialized fetal [[macrophages]] located within the mesodermal connective tissue core of the villi.

> **Mnemonic for Chorionic Villi Stages:**
> Think **C-M-V** (like the virus, but for villi development)
> *   **C**ells only (Cytotrophoblast core) = Primary
> *   **M**esoderm core added = Secondary
> *   **V**essels (Fetal blood vessels) added = Tertiary

> [!warning] Diagram Alert
> cross-section showing primary, secondary, and tertiary chorionic villi with maternal blood in the intervillous space

---

### Arachnoid Villi

Arachnoid villi are specialized structures of the meninges within the [[central nervous system]].
*   **Structure:** They are small, finger-like projections of arachnoid mater that herniate through the inner meningeal layer of the dura mater.
*   **Location:** They project predominantly into the cranial venous sinuses (most notably the [[superior sagittal sinus]]).
*   **Function:** They serve as one-way valves for the absorption and drainage of [[cerebrospinal fluid]] (CSF) from the subarachnoid space into the venous bloodstream.
*   **Arachnoid Granulations:** With advancing age, these villi enlarge, clump together, and undergo fibrosis to form pedunculated tufts known as arachnoid granulations (or Pacchionian bodies). These granulations can produce pitting (foveolae) on the inner table of the cranial bones.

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
