---
status: pending
tags: []
subject: Ophthalmology
topic: Optics And Refraction
up: 29
---
# Sturm's Conoid

**Sturm's Conoid** refers to the specific configuration of light rays formed when a bundle of parallel light rays is refracted through a **toric surface** (a surface with two different radii of curvature in two principal meridians, e.g., an astigmatic cornea or lens). Instead of converging to a single point focus, the rays form two separate focal lines with a specific geometric progression between them.

> [!warning] Diagram Alert
> Sturm's Conoid showing the bundle of rays passing through a toric lens, forming a horizontal focal line, the circle of least diffusion, and a vertical focal line. Label sections A through G.

#### Mechanism of Formation
In Regular Astigmatism, the refractive power varies uniformly from one meridian to another. There are two principal meridians (usually 90° apart):
*   **More Curved Meridian:** Has greater refractive power and brings rays to a focus earlier (anteriorly).
*   **Less Curved Meridian (Flatter):** Has less refractive power and brings rays to a focus later (posteriorly).

*Assumption for description below:* The **Vertical Meridian (VV)** is more curved (steeper) than the **Horizontal Meridian (HH)** (This represents "With-the-Rule" Astigmatism).

#### Configuration of Rays (Cross-sections A to G)
The shape of the bundle of light rays changes as it travels away from the refractive surface. These cross-sections are classically described at specific points:

| Point | Location | Shape of Bundle | Explanation |
| :--- | :--- | :--- | :--- |
| **A** | Before the first focus | **Horizontal Oval** (Oblate Ellipse) | Vertical rays are converging more rapidly than horizontal rays. |
| **B** | **First Focus** ($F_1$) | **Horizontal Line** | Vertical rays have come to a focus. Horizontal rays are still converging. |
| **C** | Between $F_1$ and $F_2$ | **Horizontal Oval** | Vertical rays are now diverging; Horizontal rays are still converging. |
| **D** | Midpoint (Dioptric mean) | **Circle** (Circle of Least Diffusion) | The divergence of vertical rays exactly equals the convergence of horizontal rays. |
| **E** | Between $F_1$ and $F_2$ | **Vertical Oval** | Divergence of vertical rays is now greater than the convergence of horizontal rays. |
| **F** | **Second Focus** ($F_2$) | **Vertical Line** | Horizontal rays have come to a focus. Vertical rays are diverging. |
| **G** | Beyond $F_2$ | **Vertical Oval** (Prolate Ellipse) | Both vertical and horizontal rays are diverging. |

#### Key Optical Concepts

1.  **Focal Interval of Sturm:**
    *   This is the linear distance between the two focal lines (i.e., the distance between Point B and Point F).
    *   The length of this interval represents the **degree of astigmatism**. A larger interval implies higher astigmatism.

2.  **Circle of Least Diffusion (COLC):**
    *   Located dioptrically midway between the two focal lines (Point D).
    *   Here, the rays form the smallest possible circular cross-section.
    *   **Clinical Significance:** This point provides the sharpest vision possible for an uncorrected astigmatic eye. In Mixed Astigmatism, the vision is comparatively better because the COLC often falls on the [[Retina|retina]].

#### Clinical Implications: Refractive Types of Astigmatism
The type of astigmatism is determined by the position of the **Retina** relative to the Sturm's Conoid.

| Position of Retina | Type of Astigmatism | Description |
| :--- | :--- | :--- |
| **At Point A** | **Compound Hypermetropic** | Both focal lines are behind the retina. |
| **At Point B** ($1^{st}$ Focus) | **Simple Hypermetropic** | Vertical meridian focused on retina; Horizontal focused behind. |
| **Between B and F** (e.g., at D) | **Mixed Astigmatism** | One focal line in front, one behind the retina. |
| **At Point F** ($2^{nd}$ Focus) | **Simple Myopic** | Horizontal meridian focused on retina; Vertical focused in front. |
| **At Point G** | **Compound Myopic** | Both focal lines are in front of the retina. |

#### Management and Correction
*   **Cylindrical Lenses:** Used to collapse the **Focal Interval of Sturm**. A cylinder acts only in one axis, moving one focal line to coincide with the other, effectively turning the conoid into a single point focus.
*   **Spherical Equivalent:** When prescribing glasses, calculating the spherical equivalent (Sphere + 1/2 Cylinder) attempts to place the Circle of Least Diffusion on the retina to minimize blur if full cylindrical correction cannot be tolerated.
*   **Pin-hole Effect:** A Pinhole improves vision in uncorrected astigmatism by cutting out peripheral rays of the conoid, reducing the size of the blur circle.

**Mnemonic for Cross-section Progression:**
"**H**e **C**an **V**ault"
*   **H**orizontal Line (First Focus)
*   **C**ircle (Least Diffusion)
*   **V**ertical Line (Second Focus)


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
