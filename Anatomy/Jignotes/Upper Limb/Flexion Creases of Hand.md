---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb
up: 310
---

# Flexion Creases of Hand

### General Features of Flexion Creases
*   **Definition:** Flexure lines (also known as skin creases or "skin joints") are permanent lines along which the skin folds during habitual movements, predominantly flexion.
*   **Structural Characteristics:** Along these creases, the skin is characteristically thin and firmly bound to the underlying [[deep fascia]]. Vertical connective tissue fibers (the vertical fibres of Grapow) are heavily concentrated on either side of the palmar creases to securely anchor the skin.
*   **Functional Significance:** They facilitate movement and increase the efficiency of the grip. By firmly tethering the skin, they constrain the intervening cushions of subcutaneous fat to provide a secure, conforming grip and prevent the skin from slipping or "degloving" during mechanical tasks.
*   **Anatomical Relation to Joints:** It is a critical clinical point that skin flexure lines do not always perfectly coincide with the underlying joint lines.

> [!warning] Diagram Alert
> Illustration showing the palmar surface of the hand with the wrist, palmar, and digital flexion creases highlighted and labeled

### Flexion Creases of the Wrist
Usually, three anterior transverse lines cross the volar (flexor) aspect of the wrist:

| Crease | Anatomical Significance |
| :--- | :--- |
| **Proximal wrist crease** | Marks the proximal limit of the flexor synovial sheaths. |
| **Intermediate wrist crease** | Corresponds to the level of the [[radiocarpal joint]] (wrist joint). |
| **Distal wrist crease** | Sits 0.5 ± 0.3 cm proximal to the [[carpal tunnel]] and marks the proximal border of the [[flexor retinaculum]]. |

### Flexion Creases of the Palm
The palm features three primary creases that allow the hand to cup and fold effectively:

*   **Radial longitudinal crease (Thenar Crease):** Curves around and bounds the thenar eminence, ending proximally close to the distal wrist crease.
*   **Proximal transverse palmar crease:** Begins at the distal end of the thenar crease and runs obliquely across the shafts of the metacarpal bones toward the middle of the hypothenar eminence. It serves as a surgical landmark for the distal extent of the deep [[thenar space]].
*   **Distal transverse palmar crease:** Begins near the cleft between the index and middle fingers, curving across the palm over the necks of the [[metacarpals]]. For the ring and little fingers, this crease lies just proximal to the underlying [[metacarpophalangeal joints]]. It represents the distal margin of the [[midpalmar space]].

*Mnemonic to remember the main palmar creases:*
**R**eally **P**erfect **D**igits 
(**R**adial longitudinal, **P**roximal transverse, **D**istal transverse)

### Flexion Creases of the Digits (Fingers)
Transverse skin creases cross the palmar aspect of the fingers in three distinct places,:

1.  **Proximal digital crease:** Located at the base of the digit. Notably, it lies approximately 12 mm *distal* to the actual metacarpophalangeal joint, which is more closely related to the distal palmar crease.
2.  **Middle digital crease:** Situated directly opposite the proximal interphalangeal joint.
3.  **Distal digital crease:** Located just proximal to the distal interphalangeal joint.

### Dorsal Creases of the Hand
While the palmar creases are deep and prominent, the dorsal aspect of the hand also possesses less regular, mainly transverse creases.
*   **Locations:** They cross the dorsal aspects of the carpal joints, metacarpophalangeal joints, and [[interphalangeal joints]].
*   **Mechanics:** These creases are most prominent when the hand and digits are in full extension. During flexion, the loose dorsal skin becomes stretched tight, and the creases temporarily disappear.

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
