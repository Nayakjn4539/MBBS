---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 204
---

# Development of Smooth Muscles

### Embryological Origins of Smooth Muscle

The development of smooth muscle is a highly organized process. While the vast majority of the body's musculature is mesodermal in origin, smooth muscles exhibit unique developmental diversity depending on their anatomical location. 

Generally, smooth muscle tissues differentiate from embryonic [[mesenchyme]]. The primary source for most visceral smooth muscle is the splanchnopleuric mesoderm, which is a subdivision of the [[lateral plate mesoderm]]. 

#### Regional Derivatives of Mesodermal Smooth Muscle
The specific mesodermal layers contributing to various smooth muscle populations are summarized below:

| Anatomical Location/System | Embryological Origin |
| :--- | :--- |
| **Gastrointestinal tract (GIT)** | Splanchnopleuric mesoderm |
| **Respiratory system** | Splanchnopleuric mesoderm |
| **Urogenital system** | [[Intermediate mesoderm]] |
| **[[Blood vessels]] and [[Lymph vessels]]** | *In situ* differentiation of general splanchnic mesoderm and somatic mesoderm |

---

### Exceptions: Smooth Muscles of Non-Mesodermal Origin

A high-yield anatomical concept is that **not all smooth muscles arise from the mesoderm**. Certain specialized smooth muscles and contractile cells are derived from the ectoderm or from [[neural crest cells]]. 

*   **Derived from Surface Ectoderm:**
    *   **Arrectores pilorum** (smooth muscles of the skin attached to hair follicles).
    *   **Myoepithelial cells** (contractile cells lining the ducts of sweat glands, mammary glands, and salivary glands).
*   **Derived from Neuroectoderm:**
    *   **Muscles of the [[iris]]** (specifically the **sphincter pupillae** and **dilator pupillae**) develop from the neuroectodermal optic cup.
    *   **Ciliaris muscle** of the eye.
*   **Derived from Neural Crest Cells:**
    *   The smooth muscle found in the walls of specific large vessels, including the **[[ascending aorta]]**, **[[pulmonary trunk]]**, and **coronary artery**.

**Mnemonic to remember the Ectodermal smooth muscles:** 
Think **"MACI"**
*   **M**yoepithelial cells (Surface ectoderm)
*   **A**rrectores pilorum (Surface ectoderm)
*   **C**iliaris (Neuroectoderm)
*   **I**ris muscles (Neuroectoderm)

---

### Myogenesis of Smooth Muscle

The cellular progression from embryonic tissue to mature smooth muscle differs fundamentally from skeletal muscle formation, primarily because smooth muscle cells **do not fuse**.

1.  **Cellular Elongation:** The precursor mesenchymal cells of the splanchnopleuric mesoderm surrounding the developing viscera elongate to become myoblasts (premuscle cells). 
2.  **Nuclear Arrangement:** These myoblasts take on a characteristic spindle shape and contain a single, centrally located oval nucleus.
3.  **Lack of Fusion:** During differentiation, the smooth muscle myoblasts remain as independent cellular units and *do not* fuse into syncytia.
4.  **Contractile Apparatus Formation:** Intracellular protein granules align in rows to synthesize the contractile myofilaments.
5.  **Maturation:** The resulting mature smooth muscle fibers are mononucleated, spindle-shaped, and arranged in layers or bundles depending on the organ.

> [!warning] Diagram Alert
> Flowchart illustrating the myogenesis of smooth muscle from undifferentiated mesenchymal cells to mononucleated spindle-shaped myoblasts, explicitly showing the lack of cellular fusion compared to skeletal muscle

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
