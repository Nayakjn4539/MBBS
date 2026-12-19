---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb
up: 330
---

# Arches of Hand

### Skeletal Arches of the Hand

The human hand possesses a highly evolved architectural framework consisting of skeletal arches. These arches create a palmar concavity that is essential for holding objects, gripping, and performing daily tasks securely. 

> [!warning] Diagram Alert
> A palmar view of the skeleton of the hand demonstrating the proximal transverse, distal transverse, and longitudinal skeletal arches

There are three primary structural arches in the hand:

#### 1. Proximal Transverse Arch
*   **Formation:** It is formed by the two rows of the carpal bones.
*   **Characteristics:** This arch is relatively rigid and maintains the concave shape of the wrist, forming the bony floor of the [[carpal tunnel]].

#### 2. Distal Transverse Arch
*   **Formation:** It is formed by the distal ends (heads) of the metacarpal bones.
*   **Mobility & Mechanics:**
    *   The 2nd and 3rd carpometacarpal joints are essentially immobile (possessing zero degrees of freedom) and form the stable central pillar of this arch.
    *   The 4th carpometacarpal joint has a slight degree of movement.
    *   The 5th carpometacarpal joint is a highly mobile saddle joint, allowing for flexion, extension, abduction, adduction, and opposition. This mobility is what deepens the arch during a tight grip.

#### 3. Longitudinal Arch
*   **Formation:** It runs along the longitudinal length of the hand, consisting of the carpal bones, metacarpal bones, and the corresponding [[phalanges]].
*   **Keystone:** The 2nd and 3rd metacarpal bones act as the central fixed "keystone" of the longitudinal arches. 
*   **Mechanics:** The 1st, 4th, and 5th metacarpal bones fold around the stable 2nd and 3rd metacarpals on the sides, allowing the hand to cup around objects.

---

### Vascular Arches of the Hand

In addition to the skeletal arches, the hand is richly supplied by arterial anastomoses known as the vascular arches. These arcades ensure continuous blood flow to the tissues even when certain vessels are compressed during various gripping actions.

> [!warning] Diagram Alert
> Illustration showing the superficial and deep palmar arches of the hand along with their contributing arteries and digital branches

#### 1. Superficial Palmar Arch
*   **Formation:** It is an arterial arcade formed primarily by the superficial branch of ulnar artery and is typically completed laterally by the superficial palmar branch of radial artery.
*   **Location:** Situated superficial to the long flexor tendons and deep to the [[palmar aponeurosis]].

#### 2. Deep Palmar Arch
*   **Formation:** Formed primarily by the terminal part of the radial artery and completed medially by the deep branch of ulnar artery.
*   **Location:** Situated deep to the long flexor tendons, resting directly on the bases of the metacarpal bones and the interossei muscles.

> **Mnemonic for Vascular Arches Dominance:**
> **"US and RD"**
> *   **U**lnar artery mainly forms the **S**uperficial arch.
> *   **R**adial artery mainly forms the **D**eep arch.

---

### Summary Table: Arches of the Hand

| Type of Arch | Name | Primary Components | Key Function / Feature |
| :--- | :--- | :--- | :--- |
| **Skeletal** | Proximal transverse arch | Two rows of carpal bones | Rigid base, forms the floor of the carpal tunnel |
| **Skeletal** | Distal transverse arch | Distal ends of metacarpal bones | Mobile at the 1st, 4th, and 5th digits to allow cupping |
| **Skeletal** | Longitudinal arch | Carpal bones, metacarpal bones, phalanges | 2nd & 3rd metacarpals act as the fixed central keystone |
| **Vascular** | [[Superficial palmar arch]] | Ulnar artery (main) + Radial artery branch | Superficial blood supply to the digits |
| **Vascular** | [[Deep palmar arch]] | Radial artery (main) + Ulnar artery branch | Deep blood supply to the palm and joints |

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
