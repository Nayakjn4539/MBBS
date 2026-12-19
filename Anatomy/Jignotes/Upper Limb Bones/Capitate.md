---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Bones
up: 287
---

# Capitate

### General Features of the Capitate
*   The capitate bone (Latin: *caput* meaning head) is the largest of the carpal bones.
*   It is centrally located within the **distal row** of the carpus.
*   It is uniquely characterized by a prominent **rounded head** that fits securely into the concavity formed by the proximal row of carpal bones.

### Anatomical Position and Articulations
The capitate bone articulates with a total of **seven bones**, acting as the central structural keystone for the architecture of the wrist joint. 

| Surface | Articulating Bone(s) |
| :--- | :--- |
| **Proximal** | [[Scaphoid]] and [[Lunate]] |
| **Distal** | 2nd, 3rd, and 4th metacarpal bones |
| **Lateral** | [[Trapezoid]] |
| **Medial** | [[Hamate]] |

> [!warning] Diagram Alert
> diagram showing the distal row of carpal bones highlighting the seven articulations of the capitate bone

### Muscle and Ligamentous Attachments
*   **Adductor pollicis muscle**: The oblique head of this intrinsic hand muscle takes its origin directly from the palmar aspect of the capitate bone (as well as the bases of the 2nd and 3rd metacarpal bones).

### Radiological and Clinical Anatomy
*   **Alignment in X-rays**: In a normal lateral radiograph of the hand and wrist, the long axes of the [[radius]], lunate, capitate bone, and the third metacarpal align approximately in a continuous, straight longitudinal line. Disruption of this alignment indicates a potential subluxation or dislocation.
*   **Ossification**: The capitate bone and the hamate are the first carpal bones to undergo ossification. Their primary centers of ossification become clearly visible in the radiographs of young infants (e.g., typically present and maturing by 2.5 years of age). 

### Mnemonic for Carpal Bones
To easily remember the lateral-to-medial sequence of the carpal bones and accurately locate the capitate bone:
*   ***S*he *L*ooks *T*oo *P*retty, *T*ry *T*o *C*atch *H*er**
    *   **Proximal row:** Scaphoid, Lunate, [[Triquetral]], [[Pisiform]].
    *   **Distal row:** [[Trapezium]], Trapezoid, **Capitate bone** (*Catch*), Hamate.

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
