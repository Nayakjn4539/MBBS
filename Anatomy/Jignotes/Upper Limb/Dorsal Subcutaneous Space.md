---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb
up: 328
---

# Dorsal Subcutaneous Space

### Dorsal Spaces of the Hand

The back of the hand contains two distinct fascial spaces located superficial and deep to the extensor tendons. These spaces are clinically significant due to their propensity to accumulate fluid or pus during infections or trauma.

1.  **Dorsal Subcutaneous Space**
2.  **[[Dorsal Subaponeurotic Space]]** (also known as the Dorsal Subtendinous Space)

> [!warning] Diagram Alert
> cross section of the hand demonstrating the locations of the dorsal subcutaneous space and the dorsal subaponeurotic space relative to the metacarpal bones and extensor tendons

---

### Dorsal Subcutaneous Space

The dorsal subcutaneous space is a potential space located immediately deep to the highly mobile and loose skin on the back of the hand. 

#### Boundaries
*   **Superficial (Roof):** Loose skin of the dorsum of the hand. This skin is very lax and can easily be pinched and lifted off from the underlying structures.
*   **Deep (Floor):** [[Deep fascia]] covering the extensor tendons.

#### Contents
The space is primarily composed of the [[superficial fascia]] which houses several vital neurovascular structures:
*   **Dorsal venous plexus (or dorsal venous network):** Formed by the union of dorsal metacarpal veins. It eventually drains into the [[cephalic vein]] laterally and the [[basilic vein]] medially.
*   **Cutaneous nerves:** Branches of the superficial branch of the radial nerve (lateral side) and the dorsal branch of the ulnar nerve (medial side) which supply the skin of the dorsum.
*   **Dorsal carpal arch:** Arterial network lying close to the wrist joint.

#### Clinical Anatomy and Applied Significance
*   **Accumulation of Edema:** Because the skin over the dorsum of the hand is extremely loose, any edema fluid resulting from local trauma, inflammation, or systemic causes rapidly accumulates in the dorsal subcutaneous space.
*   **Referred Swelling from Palmar Infections:** Infections in the palm (such as in the [[midpalmar space]] or [[thenar space]]) frequently present with marked swelling on the dorsum of the hand. This occurs because the lymphatic drainage of the palm courses toward the dorsum, and the loose dorsal skin accommodates fluid much more easily than the tightly bound palmar skin.
*   **Dorsal Subcutaneous Abscess:** Pus can collect specifically within this space following penetrating injuries, insect bites, or infected hair follicles on the back of the hand. 

---

### Comparison with the Dorsal Subaponeurotic Space

To fully understand the surgical planes of the dorsal hand, it is essential to distinguish the subcutaneous space from the deeper subaponeurotic space.

| Feature | Dorsal Subcutaneous Space | Dorsal Subaponeurotic Space |
| :--- | :--- | :--- |
| **Location** | Immediately deep to the skin | Deep to the extensor tendons |
| **Superficial Boundary** | Loose skin of the dorsum of the hand | Extensor tendons united by a thin aponeurosis |
| **Deep Boundary** | Deep fascia | Metacarpal bones and dorsal interossei muscles |
| **Primary Contents** | Dorsal venous plexus, cutaneous nerves | Loose areolar tissue |
| **Clinical Presentation** | Massive superficial swelling, easily compressible | Tense swelling, restricts movement of the extensor tendons |

### Mnemonic for the Contents of the Dorsal Subcutaneous Space
To remember the contents found within the superficial fascia of this space, use the mnemonic **VAN**:
*   **V**eins (Dorsal venous plexus)
*   **A**rteries (Dorsal carpal arch)
*   **N**erves (Cutaneous nerves)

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
