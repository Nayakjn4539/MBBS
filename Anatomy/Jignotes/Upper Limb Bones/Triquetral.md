---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Bones
up: 283
---

# Triquetral

### Triquetral Bone

The triquetral bone (also known as the triquetrum) is one of the eight carpal bones that make up the skeletal framework of the human wrist. It is positioned in the proximal row of the carpus, specifically situated medial to the [[lunate]] and directly posterior to the [[pisiform]]. 

#### Morphology and Surfaces
The bone is somewhat pyramidal in shape, allowing it to fit securely within the complex articulation of the wrist. It features several distinct surfaces:
*   **Palmar surface:** This aspect bears a distinct, oval isolated facet located on its distal part specifically for articulation with the pisiform.
*   **Dorsal and Medial surfaces:** These two surfaces are confluent (continuous) and are entirely non-articular. The dorsal aspect is extensively roughened to serve as an anchor point for strong ligaments.
*   **Proximal surface:** The proximal aspect is very smooth to comfortably match and glide against the articular disc of the triangular fibrocartilage complex.
*   **Lateral and Proximal surface:** This surface features an almost square-shaped facet that articulates with the lunate.
*   **Lateral and Distal surface:** This aspect is concavo-convex—broad proximally and narrow distally—for articulation with the [[hamate]].

#### Articulations
The triquetral bone interfaces with three bones and one major cartilaginous structure in the wrist. 

| Articulating Structure | Specific Facet/Location on Triquetral |
| :--- | :--- |
| **Pisiform** | Oval isolated facet on the distal palmar surface |
| **Lunate** | Square-shaped facet on the lateral and proximal surface |
| **Hamate** | Concavo-convex facet on the lateral and distal surface |
| **Articular disc** (of the inferior radioulnar joint) | Smooth proximal surface |

#### Ligamentous Attachments
The roughened dorsal surface of the triquetrum provides strong anchor points for several major stabilizing ligaments of the wrist:
*   **Ulnocarpal ligament**.
*   **Dorsal intercarpal ligament**.
*   **Radiolunate ligament**.
*   **Ulnar collateral ligament** (attaches to the distal portion of the dorsal surface).

#### Ossification
During skeletal maturation, the carpal bones ossify in a distinct chronological sequence. The center of ossification for the triquetral bone typically appears during early childhood. Developmentally, the appearance of the ossification center for the triquetrum precedes that of the lunate.

#### Mnemonic for Carpal Bones
To remember the anatomical arrangement of the carpal bones from lateral to medial (thumb side to pinky side), the following mnemonic is highly useful: 
*"**S**he **L**ooks **T**oo **P**retty, **T**ry **T**o **C**atch **H**er"*.

*   **Proximal row (lateral to medial):** **S**caphoid, **L**unate, **T**riquetral, **P**isiform.
*   **Distal row (lateral to medial):** **T**rapezium, **T**rapezoid, **C**apitate, **H**amate.

> [!warning] Diagram Alert
> Illustration showing the individual carpal bones from palmar and dorsal views, highlighting the pyramidal shape of the triquetral bone and its distinct articular facets for the lunate, hamate, and pisiform.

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
