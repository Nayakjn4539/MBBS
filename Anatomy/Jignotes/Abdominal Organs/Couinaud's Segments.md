---
status: pending
tags: []
subject: Anatomy
topic: Abdominal Organs
up: 637
---

# Couinaud's Segments

### Basis of Couinaud's Classification
Couinaud’s segments represent the functional anatomical divisions of the liver. The classification is based on the internal distribution of the hepatic portal vein, hepatic arteries, and biliary ducts (which run together as the portal triad) and their spatial relationship to the hepatic veins.

*   **Intrasegmental Structures**: Each segment has its own independent dual vascular inflow (hepatic artery and portal vein) and biliary drainage.
*   **Intersegmental Structures**: The hepatic veins lie in the major fissures *between* the segments and drain blood away from them into the [[inferior vena cava]].

> [!warning] Diagram Alert
> anterior and inferior view of the liver showing the eight couinaud segments divided by the three major hepatic veins and the transverse portal plane

### The Major Fissures and Functional Hemi-livers
The liver is divided into **right and left functional hemi-livers** (not corresponding to the gross anatomical right and left lobes) by a primary vertical plane. Further divisions are created by other hepatic veins and a transverse plane.

1.  **Main Portal Fissure (Cantlie's Line)**
    *   *Location*: Extends from the gallbladder fossa anteriorly to the inferior vena cava posteriorly.
    *   *Contents*: Middle hepatic vein.
    *   *Function*: Divides the liver into the right and left functional hemi-livers.
2.  **Left Portal Fissure**
    *   *Location*: Located in the left hemi-liver.
    *   *Contents*: Left hepatic vein.
    *   *Function*: Subdivides the left hemi-liver into the **left lateral** and **left medial** sectors.
3.  **Right Portal Fissure**
    *   *Location*: Located in the right hemi-liver.
    *   *Contents*: Right hepatic vein.
    *   *Function*: Subdivides the right hemi-liver into the **right anterior** and **right posterior** sectors.
4.  **Transverse Portal Plane**
    *   *Location*: An imaginary horizontal plane drawn at the level of the right and left primary branches of the portal vein.
    *   *Function*: Subdivides the four vertical sectors into **superior** and **inferior** segments.

### The Eight Functional Segments (I-VIII)
The segments are numbered using Roman numerals (I to VIII) based on a clockwise progression when viewing the anterior surface of the liver.

| Segment Number | Functional Sector | Location / Anatomical Lobe Equivalency |
| :--- | :--- | :--- |
| **Segment I** | Posterior | caudate lobe (Independent from the left/right division) |
| **Segment II** | Left Lateral Sector | Left lateral superior segment |
| **Segment III** | Left Lateral Sector | Left lateral inferior segment |
| **Segment IV** | Left Medial Sector | Left medial segment (includes the Quadrate lobe inferiorly) |
| **Segment V** | Right Anterior Sector | Right anterior inferior segment |
| **Segment VI** | Right Posterior Sector | Right posterior inferior segment |
| **Segment VII** | Right Posterior Sector | Right posterior superior segment |
| **Segment VIII** | Right Anterior Sector | Right anterior superior segment |

### Special Features of Segment I (Caudate Lobe)
*   **Independent Vascular Supply**: It receives branches from *both* the right and left hepatic arteries and portal veins.
*   **Independent Venous Drainage**: Its venous blood does not drain into the three main hepatic veins. Instead, it drains directly into the inferior vena cava via several small, short hepatic veins. 
*   *Surgical significance*: Due to its unique blood supply and drainage, Segment I can be spared during a major right or left hepatectomy, or conversely, can be resected completely independently.

### Surgical and Clinical Importance
*   **Anatomical Resections (Segmentectomies)**: Because each segment is functionally independent with its own inflow, outflow, and biliary drainage, surgeons can resect a specific diseased segment (e.g., harboring a tumor or trauma) without compromising the vascular or biliary supply of the remaining liver tissue.
*   **Live Donor Liver Transplantation**: Detailed knowledge of the segments allows surgeons to safely harvest a specific portion of a healthy liver (such as segments V, VI, VII, and VIII for a right lobe graft) to transplant into a recipient while leaving the donor with a fully functional hepatic remnant.
*   **Radiological Localization**: Computed Tomography (CT) and Magnetic Resonance Imaging (MRI) rely heavily on the hepatic veins to demarcate these segments and precisely localize liver lesions prior to surgery or biopsy.

### Mnemonics for Couinaud's Segments
To easily remember the segments, use the **Clockwise Hand Rule**:
Make a fist with your right hand and look at your knuckles. Imagine your knuckles as the superior segments and the proximal finger joints as the inferior segments.
On the anterior surface of the liver, the segments run perfectly **clockwise**, starting from the upper left:
*   **II**: Top left
*   **III**: Bottom left
*   **IV**: Middle (next to III)
*   **V**: Bottom right (next to IV)
*   **VI**: Far bottom right 
*   **VII**: Far top right
*   **VIII**: Top middle right (back to the top)
*   *(Segment I is hiding in the back, directly holding up the rest!)*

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
