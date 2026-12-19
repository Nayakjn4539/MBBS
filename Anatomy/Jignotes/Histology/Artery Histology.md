---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 98
---

# Artery Histology

### General Architecture of an Artery

Every artery is composed of three concentric layers or tunics that vary in thickness and composition depending on the size and function of the vessel. 

> [!warning] Diagram Alert
> Cross-section of an artery showing the concentric arrangement of Tunica Intima, Tunica Media, and Tunica Adventitia

**1. Tunica Intima (Innermost Layer)**
*   **Endothelium:** A single layer of simple squamous epithelium resting on a basal lamina, lined parallel to the direction of blood flow.
*   **Subendothelial connective tissue:** A thin layer of loose connective tissue containing sparse collagen fibers and elastic fibers.
*   **Internal elastic lamina:** A layer of fenestrated elastic sheets separating the intima from the media. The fenestrations permit the diffusion of nutrients to the deeper layers of the vessel wall.

**2. Tunica Media (Middle Layer)**
*   This is the thickest layer in the arterial wall.
*   It consists of concentric layers of spirally oriented vascular smooth muscle cells, interspersed with varying amounts of elastic fibers and reticular fibers.
*   The smooth muscle cells regulate blood pressure and also secrete the extracellular matrix (elastin and collagen) of this layer. 
*   It is separated from the adventitia by the **external elastic lamina**.

**3. Tunica Adventitia (Outermost Layer)**
*   A connective tissue coat consisting primarily of longitudinally running Type 1 collagen fibers and elastic fibers.
*   **Vasa vasorum** ("vessels of vessels"): Small blood vessels present in this layer that supply nutrition to the outer portions of the thick arterial wall.
*   **Nervi vasorum:** Autonomic nerve fibers that supply the vascular smooth muscles to regulate vasoconstriction.

> **Mnemonic to remember the layers from inside to out:**
> **I** **M**ake **A**rteries! 
> **I**ntima ➔ **M**edia ➔ **A**dventitia

---

### Classification of Arteries

Based on their size and the composition of the tunica media, arteries are classified into three major groups:

#### 1. Elastic Arteries (Large / Conducting Arteries)
*   **Examples:** [[Aorta]], common carotid artery, subclavian artery, and [[pulmonary trunk]].
*   **Function:** Act as conducting channels from the heart. The high elastic content allows them to expand during systole and recoil during diastole, a phenomenon known as the **Windkessel effect**, which maintains continuous blood flow.
*   **Microscopic Features:**
    *   **Tunica Intima:** The internal elastic lamina is practically indistinguishable because it blends in with the multiple elastic sheets of the underlying media.
    *   **Tunica Media:** Exceptionally thick, containing 40–70 concentric, fenestrated elastic lamellae with relatively few smooth muscle fibers interspersed between them.
    *   **Tunica Adventitia:** Relatively thin connective tissue layer containing prominent vasa vasorum.

#### 2. Muscular Arteries (Medium-Sized / Distributing Arteries)
*   **Examples:** Radial artery, ulnar artery, [[brachial artery]], and [[femoral artery]].
*   **Function:** Distribute blood to specific organs and regulate flow via vasoconstriction and vasodilation.
*   **Microscopic Features:**
    *   **Tunica Intima:** Scanty subendothelial connective tissue makes the wavy **internal elastic lamina** extremely prominent and clearly identifiable.
    *   **Tunica Media:** Predominantly composed of concentric smooth muscle fibers (up to 40 layers) with very few elastic fibers. *Note: The tunica media here does not contain fibroblasts*.
    *   **Tunica Adventitia:** Relatively thicker than in elastic arteries. It is separated from the media by a distinct **external elastic lamina**.

> [!warning] Diagram Alert
> Side-by-side histological comparison of an Elastic Artery versus a Muscular Artery, highlighting the wavy internal elastic lamina in the muscular artery

#### Comparison: Elastic vs. Muscular Artery

| Feature | Elastic Artery | Muscular Artery |
| :--- | :--- | :--- |
| **Tunica Intima** | Internal elastic lamina is not clearly identifiable. | Prominent, wavy internal elastic lamina is clearly visible. |
| **Tunica Media** | Consists of many thick, fenestrated elastic laminae with few smooth muscles. | Consists of many layers of smooth muscle cells with very few elastic fibers. |
| **Tunica Adventitia** | Relatively thin layer of connective tissue. | Relatively thick layer of fibroelastic connective tissue. |
| **Examples** | Aorta, carotid arteries. | Brachial artery, femoral artery. |

#### 3. Arterioles (Small Arteries)
*   **Size:** Diameter ranges from 10 to 100 µm.
*   **Function:** Arterioles regulate the flow of blood into the capillary plexus and are the primary determinants of systemic vascular resistance and blood pressure.
*   **Microscopic Features:**
    *   **Tunica Intima:** Internal elastic lamina is prominent in larger arterioles but becomes absent in smaller terminal arterioles (<50 µm).
    *   **Tunica Media:** Very thin, composed of only 1 to 2 continuous layers of smooth muscle cells.
    *   **Tunica Adventitia:** Extremely thin, merging with surrounding connective tissue.
*   *Specialized Structure:* **Metarterioles** are the terminal branches that supply capillaries. Their smooth muscle layer is discontinuous, forming precapillary sphincters that precisely control local blood flow.

---

### Applied Anatomy & Clinical Pathology

*   **Arteriosclerosis:** A natural phenomenon of aging where the arterial walls become stiff and lose their elasticity.
*   **[[Atherosclerosis]]:** Primarily affects large and medium-sized arteries. It is characterized by the accumulation of lipid vacuoles (cholesterol esters) within smooth muscle cells and [[macrophages]] in the tunica intima, converting them into **foam cells**. This forms an atheromatous plaque, which narrows the lumen and can lead to ischemia, myocardial infarction, or stroke.
*   **[[Aneurysm]]:** A sac-like dilatation of an arterial wall due to structural weakness, often seen when elastic fibers are pathologically replaced by collagen. Aneurysms are associated with atherosclerosis, [[syphilis]], and genetic connective tissue disorders such as **[[Marfan syndrome]]** and **[[Ehlers-Danlos syndrome]]**.
*   **Hypertension:** Sustained high blood pressure (>140/90 mmHg). Over time, it causes hypertrophy of vascular smooth muscle cells, decreased elastic fibers, and increased collagen in the vessel walls, further increasing vascular resistance.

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
