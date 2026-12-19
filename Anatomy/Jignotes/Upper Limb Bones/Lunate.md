---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Bones
up: 282
---

# Lunate

### Lunate Bone

The lunate is a small, half-moon-shaped or crescentic bone located in the proximal row of the carpal bones of the wrist. It plays a critical role in the biomechanics of the [[radiocarpal joint]] and midcarpal joint. 

#### Anatomical Features and Surfaces
The lunate possesses six surfaces, with specific characteristics that aid in side determination and orientation:

*   **Proximal Surface:** Smooth and convex. It articulates with the distal end of the [[radius]] and the articular disc of the distal radio-ulnar joint.
*   **Distal Surface:** Deeply concave to accommodate the medial part of the head of the [[capitate]].
*   **Palmar (Volar) Surface:** Rough and almost triangular. Unlike the general rule for most carpal bones (where the dorsal surface is larger), the palmar surface of the lunate is distinctly larger and wider than its dorsal surface.
*   **Dorsal Surface:** Rough and smaller than the palmar surface.
*   **Lateral Surface:** Narrow. Features a flat, semilunar articular facet for articulation with the [[scaphoid]].
*   **Medial Surface:** Almost square-shaped. Features a quadrilateral articular surface for the [[triquetral]] and is separated from the distal surface by a curved ridge.

#### Morphological Variations
Based on its distal articulation, the lunate presents in two distinct anatomical variations:
*   **Type I Lunate (35–55%):** Lacks an articulation with the [[hamate]].
*   **Type II Lunate (45–65%):** Possesses an additional medial facet on its distal surface that articulates with the hamate during wrist adduction. 

#### Articulations of the Lunate
The lunate forms critical joint complexes by articulating with several adjacent bones in the wrist.

| Articulating Bone | Surface of Lunate | Joint Formed |
| :--- | :--- | :--- |
| **Radius** | Proximal | Radiocarpal joint (Wrist joint) |
| **Articular disc** | Proximal | Radiocarpal joint |
| **Scaphoid** | Lateral | Intercarpal joint |
| **Triquetral** | Medial | Intercarpal joint |
| **Capitate** | Distal | Midcarpal joint |
| **Hamate** *(in Type II only)* | Distal (medial edge) | Midcarpal joint |

#### Blood Supply
The arterial supply to the lunate relies on variable palmar and dorsal arteries that enter the bone. Up to eight small vessels (typically three on the dorsal surface and five on the palmar surface) enter the bone and divide into smaller branches. The intraosseous anastomoses are highly variable, rendering some individuals more susceptible to [[avascular necrosis]].

#### Clinical Anatomy

*   **Lunate Dislocation:** The lunate is the most commonly dislocated carpal bone. Anterior (palmar) dislocation can compress the [[median nerve]] within the [[carpal tunnel]], presenting clinically as [[carpal tunnel syndrome]], which includes tingling, numbness, and wasting of the thenar eminence (ape-like thumb deformity).
*   **Kienböck’s Disease:** A condition characterized by the slowly progressing avascular necrosis (osteonecrosis) of the lunate. 
    *   *Aetiology:* Believed to be caused by impaired arterial blood supply, obstructed venous outflow, trauma, or mechanical factors such as negative ulnar variance.
    *   *Pathology:* The bone becomes sclerotic and subsequently collapses. The relative height of the lunate to the capitate diminishes.
    *   *Clinical Features:* Patients present with pain and stiffness of the wrist, though early stages may only be detectable via [[magnetic resonance imaging]] (MRI).

#### Mnemonic for Carpal Bones
To remember the arrangement of the carpal bones from lateral to medial, starting with the proximal row and moving to the distal row:
***"She Looks Too Pretty, Try To Catch Her"***
*   **Proximal Row:** **S**caphoid, **L**unate, **T**riquetral, **P**isiform
*   **Distal Row:** **T**rapezium, **T**rapezoid, **C**apitate, **H**amate

> [!warning] Diagram Alert
> right hand carpal bones highlighting the lunate and its articulating surfaces with the radius, scaphoid, triquetral, and capitate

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
