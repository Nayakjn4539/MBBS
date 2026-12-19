---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Bones
up: 286
---

# Trapezoid

### Trapezoid Bone

The trapezoid bone (Greek: *baby’s shoe*) is a small, irregular carpal bone located in the distal row of the carpus (wrist). It is the smallest bone in the distal row and plays a vital role in providing a stable base for the second metacarpal bone.

> [!warning] Diagram Alert
> Illustration of the right hand carpal bones highlighting the trapezoid bone in the distal row, showing its articulations with the scaphoid, capitate, trapezium, and second metacarpal

#### General Features and Morphology
*   **Size and Shape:** It is a small, irregular, wedge-shaped short bone. 
*   **Surface Disparity:** The rough dorsal surface is significantly larger and wider than the rough palmar surface.
*   **Palmar Extension:** The palmar non-articular surface is narrow but prolonged anteriorly.
*   **Distal Expansion:** The distal articular surface is distinctly larger than the proximal articular surface.

#### Anatomical Position and Side Determination
To determine the side of the trapezoid bone, observe the following specific points:
1.  **Distal vs. Proximal:** The distal articular surface is larger than the proximal one.
2.  **Dorsal vs. Palmar:** The palmar non-articular surface is noticeably smaller and narrower than the dorsal non-articular surface.
3.  **Lateral vs. Medial:** The lateral surface articulates with the [[trapezium]], while the medial surface has a concave facet for the [[capitate]].

#### Articulations
The trapezoid articulates with four bones. It acts as a firmly wedged keystone, interlocking the carpal arch with the metacarpus.

| Surface | Articulating Bone | Articular Feature |
| :--- | :--- | :--- |
| **Proximal** | Scaphoid bone | Smooth facet |
| **Distal** | Second metacarpal bone | Triangular surface; convex transversely and concave at right-angles to this (saddle-like) |
| **Lateral** | Trapezium bone | Flat/smooth facet |
| **Medial** | Capitate bone | Concave facet articulating with the distal part of the capitate |

#### Non-Articular Surfaces
*   **Dorsal surface:** Broad, rough, and provides attachment for dorsal carpal ligaments.
*   **Palmar surface:** Narrow, rough, and prolonged. It provides attachment for palmar carpal ligaments.

#### Ossification
*   The trapezoid bone ossifies from a single primary center of ossification which typically appears around **6 years of age** (it is usually the last carpal bone to ossify after the [[pisiform]]).

#### Clinical Anatomy
*   **Fractures:** Isolated fractures of the trapezoid bone are exceedingly rare (accounting for less than 1% of all carpal fractures). This is due to its highly protected, wedged position firmly nestled between the trapezium, capitate, [[scaphoid]], and the rigid base of the second metacarpal.
*   **Mechanism of Injury:** When injured, it typically requires high-energy axial loading forces transmitted through the second metacarpal (e.g., punching a hard surface).

#### Mnemonic for Carpal Bones
To remember the arrangement of the carpal bones from lateral to medial (proximal row, then distal row):
**"She Looks Too Pretty, Try To Catch Her"**
*   **Proximal Row:** **S**caphoid, **L**unate, **T**riquetrum, **P**isiform
*   **Distal Row:** **T**rapezium, **T**rapezoid, **C**apitate, **H**amate
*(The trapezoid is the second "T" in the distal row).*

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
