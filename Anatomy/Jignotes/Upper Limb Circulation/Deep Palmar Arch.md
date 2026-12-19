---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Circulation
up: 348
---

# Deep Palmar Arch

### Formation and Anatomy
The deep palmar arch is a major arterial anastomosis located in the palm of the hand, providing critical collateral circulation to the upper limb. 

*   **Primary Contributor:** It is formed mainly by the terminal portion of the radial artery after it enters the palm from the anatomical snuffbox by passing between the two heads of the first dorsal interosseous muscle and the two heads of the adductor pollicis muscle.
*   **Completion:** The arch is completed medially at the base of the fifth metacarpal bone by anastomosing with the deep palmar branch of the ulnar artery.

> [!warning] Diagram Alert
> schematic representation of the formation relations and branches of the deep palmar arch

### Anatomical Relations
The deep palmar arch is situated deep within the fascial compartments of the hand. 
*   **Superficial (Anterior) Relations:** It lies deep to the oblique head of the adductor pollicis muscle, the long flexor tendons of the fingers, and the lumbrical muscles.
*   **Deep (Posterior) Relations:** It rests directly on the proximal parts of the shafts of the metacarpal bones and the interossei muscles.
*   **Concavity:** The arch has a slight distal convexity. The deep branch of the ulnar nerve lies directly within the concavity of the arch, running laterally alongside it to supply the deep intrinsic muscles of the hand.

### Branches of the Deep Palmar Arch
The branches of the deep palmar arch primarily supply the deep structures of the palm, bones, and joints. 

*   **Palmar metacarpal arteries (Three):** These run distally along the interossei muscles in the 2nd, 3rd, and 4th intermetacarpal spaces. They supply nutrient branches to the medial four [[metacarpals]] and eventually join the common palmar digital arteries (branches of the [[superficial palmar arch]]) near the digital clefts.
*   **Perforating branches (Three):** These branches cross the 2nd, 3rd, and 4th interosseous spaces between the heads of the corresponding dorsal interosseous muscles. They pass to the dorsum of the hand to anastomose with the dorsal metacarpal arteries.
*   **Recurrent branches:** These small vessels ascend proximally anterior to the carpal bones. They supply the intercarpal articulations and terminate by joining the palmar carpal arch.

> **Mnemonic for Branches of Deep Palmar Arch:**
> **PPR** (Like taking the pulse: *Palmar Pulse Rate*)
> *   **P**almar metacarpal arteries
> *   **P**erforating branches
> *   **R**ecurrent branches

### Surface Marking
To clinically locate the deep palmar arch on the surface of the hand, the following landmark points are utilized:
1.  **Point 1:** Marked near the proximal end of the first intermetacarpal space.
2.  **Point 2:** Marked just distal to the hook of the hamate bone.
*   **Connecting Line:** A 4 cm horizontal line with a slight distal convexity joining these two points represents the arch. 
*   **Topographical Note:** It lies approximately 1.2 cm proximal to the superficial palmar arch, exactly distal to the bases of the metacarpal bones.

### Comparison: Deep vs. Superficial Palmar Arch

| Feature | Deep Palmar Arch | Superficial Palmar Arch |
| :--- | :--- | :--- |
| **Major Arterial Contributor** | Radial artery | Ulnar artery |
| **Minor Arterial Contributor** | Deep palmar branch of the ulnar artery | Superficial palmar branch of the radial artery |
| **Location / Depth** | Deep to long flexor tendons and [[lumbricals]] | Superficial to long flexor tendons, deep to [[palmar aponeurosis]] |
| **Position relative to wrist** | ~4 cm distal to the distal wrist crease | ~5.2 cm distal to the distal wrist crease (more distal) |
| **Accompanying Nerve** | Deep branch of the ulnar nerve (in its concavity) | Digital branches of the [[median nerve]] and [[ulnar nerve]] |
| **Primary Branches** | Palmar metacarpal arteries, Perforating branches, Recurrent branches | Common palmar digital arteries |

### Clinical Anatomy
*   **Hemorrhage Control:** Severe bleeding from the deep palmar arch is notoriously difficult to ligate and control due to its profound depth, proximity to critical nerves (like the deep branch of the ulnar nerve), and the extensive dual collateral supply from both the radial and ulnar systems.
*   **Allen's Test:** This clinical maneuver assesses the patency of the anastomoses between the radial and ulnar arteries via the palmar arches before performing an arterial puncture (e.g., drawing arterial blood gases from the radial artery).
*   **Anatomical Variations:** The deep palmar arch is incomplete in approximately 5% of individuals, which can compromise collateral circulation if either the radial or ulnar artery becomes occluded.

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
