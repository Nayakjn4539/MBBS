---
status: pending
tags: []
subject: Pathology
topic: Blood Vessels
up: 352
---

# Vascular Structure and Function

#### General Overview
The blood vessels form a closed circuit designed for the transport of blood from the left side of the heart to the metabolizing cells of the body, and then back to the right side of the heart. The blood, which carries oxygen, nutrients, and metabolic waste products, is routed through a continuous network of vessels:
*   **Arteries**
*   **Arterioles**
*   **Capillaries**
*   **Venules**
*   **Veins**

These vessels differ from one another in their structural composition and function. The specific composition of the vessel wall at any given site within the vascular tree adapts to functional requirements and hemodynamic demands (such as pressure and pulsatility), which in turn influences the nature and consequences of pathologic injuries at those sites.

> [!warning] Diagram Alert
> schematic flowchart illustrating the closed circuit of the cardiovascular system from the heart through arteries, capillaries, and veins

#### Basic Architecture of Blood Vessels
With the exception of capillaries, all blood vessels share a general, three-layered architectural plan. From the innermost layer to the outermost layer, these structural tunics are:

**1. Tunica Intima**
*   This is the thinnest, innermost layer of the vessel wall.
*   It is composed of a single layer of flattened cells, known as the **lining endothelium**.
*   The [[Mechanisms maintining Fluidity of Blood\|endothelial cells]] are supported by a polysaccharide matrix composed of [[Alveolar-Capillary Membrane|collagen]], [[Mucopolysaccharides#Proteoglycans|proteoglycans]], and elastin.
*   Just external to the endothelium lies a thin layer of **sub-endothelial connective tissue**.
*   The intima is separated from the underlying media by circularly arranged elastic bands known as the **internal elastic lamina**.

**2. Tunica Media**
*   This is the middle layer and is typically the thickest layer in the vessel.
*   It is primarily composed of surrounding **smooth muscle cells** and [[Pathogenesis of Atherosclerosis|extracellular matrix]] (ECM).
*   The outer boundary of the media is marked by the **external elastic lamina**.

**3. Tunica Externa (or Tunica Adventitia)**
*   The outermost layer, which provides supportive connective tissue to the vessel.
*   It contains the **vasa vasorum** (small "vessels of vessels" that supply blood to the outer layers of large vessel walls) and the **nervi vasorum** (nerve fibers supplying the vessel).

> [!warning] Diagram Alert
> cross-sectional drawing of a blood vessel demonstrating the three layers: tunica intima, tunica media, and tunica adventitia, including the internal and external elastic laminas, vasa vasorum, and nervi vasorum

#### Types of Arteries
Depending upon their caliber and specific histologic features, arteries are further classified into three main types:
*   **Large (elastic) arteries:** Designed to handle the high pressure and pulsatile flow directly from the heart.
*   **Medium-sized (muscular) arteries:** Capable of contracting and relaxing to regulate regional blood supply.
*   **Arterioles:** The smallest arterial branches that regulate blood flow into the capillary beds.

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
