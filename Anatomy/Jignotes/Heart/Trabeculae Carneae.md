---
status: pending
tags: []
subject: Anatomy
topic: Heart
up: 520
---

# Trabeculae Carneae

The trabeculae carneae (Latin for "meaty ridges") are irregular, muscular elevations projecting from the inner surfaces of the right and left Ventricles of the heart. They give the ventricular walls a rough, sponge-like and honeycombed appearance, which sharply contrasts with the smooth walls of the ventricular outflow tracts (e.g., the conus arteriosus in the right ventricle).

#### Classification and Types
Anatomically, the trabeculae carneae are classified into three distinct morphological types based on their attachment to the ventricular wall:

| Type | Morphological Feature | Example / Detail |
| :--- | :--- | :--- |
| **Ridges (Fixed Elevations)** | Raised linear muscular bands attached to the ventricular wall along their entire length. | Supraventricular crest (*Crista supraventricularis*). |
| **Bridges** | Muscular bands attached to the ventricular wall only at their two ends, leaving the central portion free. | Septomarginal trabecula (Moderator band). |
| **Pillars** | Cone-shaped muscles with their base attached to the ventricular wall and apex completely free in the cavity. | Papillary muscles. |

> [!warning] Diagram Alert
> Interior of the right ventricle showing the three morphological types of trabeculae carneae including the moderator band and papillary muscles

#### Detailed Anatomy of Key Structures

**1. Papillary Muscles (Pillars)**
*   These represent the most prominent and functionally critical type of trabeculae carneae. 
*   Their free apical ends attach to the fibrous cords known as *chordae tendineae*, which in turn anchor to the free edges of the atrioventricular valves (tricuspid and mitral valves).
*   *Mechanism:* During ventricular systole, the Papillary muscles contract early, pulling on the chordae tendineae. This tension prevents the valve cusps from prolapsing or everting into the atria due to the high ventricular pressure, effectively preventing the backflow of blood.

**2. Septomarginal Trabecula (Moderator Band)**
*   This is a highly specialized "bridge" type of trabecula carnea found exclusively in the right ventricle.
*   *Extent:* It stretches across the lower part of the ventricular cavity, from the interventricular septum to the base of the anterior papillary muscle.
*   *Content:* It houses the Right bundle branch of the cardiac conducting system.
*   *Mechanism:* It acts as an electrical "shortcut," allowing conduction impulses to reach the anterior papillary muscle simultaneously with the rest of the ventricle. This ensures that the papillary muscle contracts just before the main ventricular wall, securing the tricuspid valve before peak systolic pressure hits.

#### Functional Significance
*   **Reduces Suction:** If the inner walls of the ventricles were completely flat and smooth, the walls could stick together like suction cups after each contraction. The irregular surface created by the trabeculae carneae breaks this vacuum effect, allowing the chambers to expand and fill easily during diastole.
*   **Optimizes Pumping Efficiency:** The network of muscle fibers helps to wring out blood efficiently from the ventricles, much like twisting a wet towel.
*   **Accommodates Conduction:** They serve as vital physical conduits for the heart's electrical wiring.

#### Mnemonic
To easily remember the three types of Trabeculae Carneae, use the mnemonic:
**R**eally **B**rave **P**illars
*   **R**idges
*   **B**ridges
*   **P**illars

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
