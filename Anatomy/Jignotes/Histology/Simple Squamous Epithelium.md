---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 46
---

# Simple Squamous Epithelium

> [!warning] Diagram Alert
> transverse and surface view of simple squamous epithelium showing the half-fried egg appearance and flat bulging nuclei

#### Structural Features
* **Cellular Arrangement:** This tissue is composed of a single layer of flattened, polygonal squamous cells that rest firmly on a continuous [[basement membrane]].
* **Dimensions:** The length of the cell is significantly greater than its breadth, creating a highly attenuated profile.
* **Cytoplasm:** The cells contain a very thin, sparse layer of eosinophilic (pink-staining) [[cytoplasm]].
* **Nucleus:** The nucleus is flat, elongated, and centrally placed. Due to the extreme thinness of the cell body, the nucleus produces a distinct bulging on the cell surface.
* **Visual Appearance:**
  * *Top/Surface View:* When viewed from the apical surface, the cells appear irregularly shaped or polygonal, fitting tightly together like floor tiles.
  * *Cross-Sectional View:* In a perpendicular section, the cells distinctly resemble a "half-fried egg," where the bulging nucleus acts as the yolk and the attenuated peripheral cytoplasm represents the egg white.

#### Core Functions
Because these cells form an ultra-thin barrier, they are not designed to withstand heavy mechanical friction or facilitate massive secretion. Instead, their primary functions include:
* **Diffusion of gases:** Crucial for rapid respiratory exchange in the pulmonary system.
* **Filtration of fluids:** Essential for generating ultrafiltrate in the renal system.
* **Rapid Transport:** Facilitates the efficient and rapid exchange of metabolic substances and nutrients across barrier membranes.

#### Anatomical Locations
The distribution of simple squamous epithelium correlates directly with its physiological need for high permeability. 

| Tissue/Organ | Specific Structure | Histological Note |
| :--- | :--- | :--- |
| **Lungs** | Lung alveoli | Forms an ultra-thin barrier (composed of Type I pneumocytes) for optimal gaseous exchange. |
| **Cardiovascular System** | Endothelium & Endocardium | Lines the inner luminal surface of [[blood vessels]], lymphatic vessels, and the internal chambers of the heart. |
| **Body Cavities** | Mesothelium | Lines the extensive serous cavities of the body, including the [[pericardium]], [[peritoneum]], and [[pleura]]. |
| **Kidneys** | Bowman's capsule | Forms the parietal (outer) layer of the capsule, supporting the renal filtration apparatus. |
| **Kidneys** | [[Loop of Henle]] | Lines the thin segment (ansa nephroni) allowing for passive water and ion transport. |
| **Eye** | Corneal endothelium | Lines the posterior surface of the [[cornea]], aiding in corneal hydration and transparency. |

#### Mnemonic
To easily remember the most high-yield locations for simple squamous epithelium, remember that materials **BEAM** across it:
* **B**lood vessels (Endothelium) & **B**owman's capsule
* **E**ndocardium
* **A**lveoli of the lungs
* **M**esothelium (lining the serous body cavities)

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
