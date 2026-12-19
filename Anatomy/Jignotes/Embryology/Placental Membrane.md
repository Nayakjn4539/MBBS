---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 184
---

# Placental Membrane

### Placental Membrane (Placental Barrier)

The placental membrane, also known as the maternal-fetal barrier, is a composite, semi-permeable tissue layer that completely separates the maternal blood within the intervillous space from the fetal blood circulating inside the capillaries of the chorionic villi. 

Despite the close proximity and counter-current flow of both circulations, maternal and fetal blood *do not mix* under normal physiological conditions. Instead, all interchanges of oxygen, nutrition, and waste products take place across this highly specialized filtration barrier.

Because maternal blood directly bathes the surface of the fetal [[chorion]] (specifically, the syncytiotrophoblast), the human [[placenta]] is classified phylogenetically as a **haemochorial placenta**.

---

#### Histological Structure in Early Pregnancy (Up to 20 Weeks)
In the first two trimesters, the placental membrane is relatively thick and forms a robust cellular barrier. It is composed of **four distinct layers** extending from the fetal erythrocytes to the maternal erythrocytes:

1. **Fetal capillary endothelium**: A single layer of continuous, non-fenestrated endothelial cells lining the fetal blood vessels, resting on its own basement membrane. 
2. **Extraembryonic mesoderm**: The loose connective tissue core of the chorionic villus, containing scattered fetal macrophages known as Hofbauer cells.
3. **Cytotrophoblast (Langhans' layer)**: A continuous, single inner layer of mono-nucleated cuboidal cells resting on a basement membrane. 
4. **Syncytiotrophoblast**: The thick, multinucleated, continuous outer layer of protoplasm that bears microvilli and is in direct contact with the maternal blood in the intervillous space.

> [!warning] Diagram Alert
> cross-section of a primary/secondary/tertiary chorionic villus in early pregnancy showing the four distinct layers separating fetal and maternal blood

---

#### Histological Structure in Late Pregnancy (After 20 Weeks to Term)
As the fetus grows, its metabolic and oxygen demands increase exponentially. To enhance the efficiency of transplacental transport, the placental membrane undergoes significant structural modifications and extensive thinning (reducing the diffusion distance to as little as 2–3 µm). 

The barrier is modified into a highly efficient **vasculosyncytial membrane** via the following changes:
*   **Loss of the Cytotrophoblast:** The cytotrophoblast layer stretches, becomes discontinuous, and largely disappears. 
*   **Thinning of Syncytiotrophoblast:** The syncytiotrophoblast layer becomes highly attenuated (thinned out). Its nuclei clump together and migrate to form localized aggregations known as **syncytial knots**.
*   **Peripheral Migration of Fetal Capillaries:** The fetal capillaries dilate and migrate outward to the periphery of the villus, coming to lie immediately deep to the thinned-out syncytiotrophoblast.
*   **Reduction of Mesoderm:** The intervening connective tissue stroma becomes highly compressed and edematous.

As a result, the late placental membrane is primarily reduced to just three layers:
1. **Fetal capillary endothelium**
2. **Fused basement membranes** (of the endothelium and trophoblast)
3. **Attenuated syncytiotrophoblast**

> [!warning] Diagram Alert
> cross-section of a mature tertiary chorionic villus at term, illustrating the thinned vasculosyncytial membrane and the formation of syncytial knots

---

#### Comparison: Early vs. Late Placental Membrane

| Feature | Early Pregnancy (< 20 weeks) | Late Pregnancy (> 20 weeks to Term) |
| :--- | :--- | :--- |
| **Overall Thickness** | Thicker barrier | Extremely thin (2–3 µm) |
| **Number of Layers** | 4 layers | Essentially 3 structural layers |
| **Cytotrophoblast** | Continuous, well-defined layer | Discontinuous or entirely absent |
| **Syncytiotrophoblast** | Thick, uniformly nucleated | Highly attenuated; nuclei clump into syncytial knots |
| **Fetal Capillaries** | Centrally located within the villus | Dilated and peripherally displaced against the trophoblast |
| **Transport Efficiency** | Lower | Significantly higher due to reduced diffusion distance |

---

#### Functions of the Placental Membrane
The placental membrane is an intensely active tissue layer that acts as a selectively permeable gateway rather than a strict barrier:
*   **Gas Exchange:** Diffusion of $O_2$ from mother to fetus, and $CO_2$ from fetus to mother.
*   **Nutrient Transport:** Facilitated diffusion and active transport of glucose, amino acids, free fatty acids, and vitamins.
*   **Excretion:** Transfer of fetal waste products like urea, uric acid, and bilirubin into the maternal circulation.
*   **Endocrine Function:** Secretion of vital hormones (e.g., [[Human chorionic gonadotropin]], placental estrogen, and placental progesterone) directly into the maternal circulation by the syncytiotrophoblast.

---

#### 🧠 Mnemonic for the Placental Barrier

To easily remember the layers of the placental membrane from the **maternal side to the fetal side** in early pregnancy, remember:
**"S**ome **C**ells **M**ake **E**ndothelium**"**

*   **S** = **Syncytiotrophoblast** (outermost, touches maternal blood)
*   **C** = **Cytotrophoblast**
*   **M** = **Mesoderm** (Extraembryonic connective tissue)
*   **E** = **Endothelium** (of the fetal capillary)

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
