---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Circulation
up: 347
---

# Superficial Palmar Arch

The superficial palmar arch is a vital arterial anastomosis located in the palm of the hand, providing a continuous blood supply to the digits even when grasping objects.

#### Formation and Variants
*   **Main Contributor:** The arch is formed primarily as the direct continuation of the ulnar artery beyond the [[flexor retinaculum]] (via its superficial palmar branch).
*   **Completion:** On the lateral side, it is most commonly completed by the superficial palmar branch of the radial artery. 
*   **Variants:** The arch exhibits significant anatomical variation. 
    *   In about one-third of cases, the arch is completely formed by the ulnar artery alone without radial contribution.
    *   In another one-third of cases, it is completed by the superficial palmar branch of the radial artery.
    *   In the remaining third, it is completed by either the arteria radialis indicis, the princeps pollicis artery, or an enlarged median artery.

#### Course and Relations
The arch crosses the palm with a slight convexity directed distally toward the fingers. Its most distal point lies at the level of the distal border of the fully extended thumb.
*   **Superficial (Anterior) Relations:** The arch is covered by the [[skin]], [[palmaris brevis]] muscle, and the tough central part of the [[palmar aponeurosis]].
*   **Deep (Posterior) Relations:** It crosses over the flexor digiti minimi, the long flexor tendons of the fingers, the [[lumbricals]], and the digital branches of the [[median nerve]].

#### Branches
The superficial palmar arch primarily supplies the medial 3½ digits of the hand.
1.  **Proper Palmar Digital Artery:** A single branch leaves the arch under the palmaris brevis to supply the medial side of the little finger.
2.  **Common Palmar Digital Arteries:** Three common branches arise from the convexity of the arch. They run distally resting on the second, third, and fourth lumbricals.
    *   At the digital clefts, these lateral three branches are joined by corresponding palmar metacarpal arteries from the [[deep palmar arch]].
    *   They subsequently bifurcate into proper palmar digital arteries that run along the contiguous sides of the index, middle, ring, and little fingers.

#### Surface Marking
To surface mark the superficial palmar arch, join the following key landmarks with a curved line (convexity pointing towards the fingers):
*   **Point 1:** Just lateral and distal to the pisiform bone.
*   **Point 2:** The hook of hamate.
*   **Point 3:** The center of the palm, corresponding to the level of the distal margin of the fully extended thumb.
*   *Note:* The arch is located approximately 5.2 ± 0.8 cm distal to the distal wrist crease.

> [!warning] Diagram Alert
> schematic representation of the superficial and deep palmar arches of the hand showing their formation, branches, and anastomoses

#### Comparison of Palmar Arches

| Feature | Superficial Palmar Arch | Deep Palmar Arch |
| :--- | :--- | :--- |
| **Main Arterial Contribution** | Ulnar artery (superficial palmar branch) | Radial artery (terminal part) |
| **Completing Artery** | Radial artery (superficial palmar branch) | Ulnar artery (deep palmar branch) |
| **Position in Palm** | Superficial to long flexor tendons and lumbricals | Deep to long flexor tendons and lumbricals |
| **Distal Extent** | Level of the distal border of fully extended thumb | ~1.2 cm proximal to the superficial arch |
| **Major Branches** | Common palmar digital arteries, Proper palmar digital artery | Palmar metacarpal arteries, perforating branches, recurrent branches |

> **Mnemonic:** **SU**per **DR**octor 
> **S**uperficial palmar arch is mainly formed by the **U**lnar artery.
> **D**eep palmar arch is mainly formed by the **R**adial artery.

#### Clinical Anatomy
*   **Allen's Test:** This clinical test is utilized to check the patency of the radial artery and ulnar artery and assess the adequacy of the collateral circulation provided by the palmar arches. The patient clenches a tight fist to blanch the palm while the examiner compresses both arteries at the wrist. Releasing one artery (e.g., the ulnar artery) should cause the palm to turn pink immediately, signifying that the un-occluded artery can sufficiently supply the hand through the superficial palmar arch.
*   **Laceration Injuries:** Because of the rich arterial anastomosis between the radial and ulnar systems in the palm, lacerations of the palmar arches bleed profusely. Ligating only the injured vessel proximal to the cut might not stop the hemorrhage because retrograde flow from collateral channels will continue to supply the damaged arch.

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
