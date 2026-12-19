---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb
up: 307
---

# Upper Triangular Spaces

### Upper Triangular Space

The upper triangular space is a clinically important intermuscular space located in the scapular region of the upper limb. It acts as a conduit for neurovascular structures passing between the anterior and posterior compartments of the [[shoulder joint]] area. 

> [!warning] Diagram Alert
> Boundaries and contents of the upper and lower triangular spaces in the posterior scapular region

#### Boundaries
The boundaries of the upper triangular space are formed by the surrounding musculature of the [[scapula]] and the arm:
*   **Superiorly / Medially:** Teres minor muscle.
*   **Inferiorly:** Teres major muscle.
*   **Laterally:** Long head of triceps brachii.

#### Contents
*   **Vessels:** Only the circumflex scapular vessels (artery and vein) pass through this space.
*   *Note:* The circumflex scapular artery winds around the lateral border of the scapula to participate in the extensive anastomotic network around the scapular body.

---

### Differentiation from the Lower Triangular Space

It is crucial to distinguish the upper triangular space from the lower triangular space (often referred to clinically as the triangular interval), which is located diagonally opposite to it. 

| Feature | Upper Triangular Space | Lower Triangular Space |
| :--- | :--- | :--- |
| **Superior Boundary** | Teres minor muscle | Lower border of the teres major muscle |
| **Medial/Inferior Boundary** | Teres major muscle (located inferiorly) | Lateral border of the long head of triceps brachii (located medially) |
| **Lateral Boundary** | Long head of triceps brachii | Medial border of the [[humerus]] |
| **Contents** | Circumflex scapular vessels | [[Radial nerve]] and profunda brachii vessels |

#### Clinical and Surgical Significance
*   **Scapular Anastomosis:** The circumflex scapular artery emerging from the upper triangular space heavily contributes to the collateral circulation around the shoulder. This arterial anastomosis is vital for maintaining blood flow to the upper limb if the distal part of the subclavian artery or proximal part of the [[axillary artery]] is blocked or ligated.
*   **Nerve Vulnerability:** While the upper triangular space contains no major nerves, understanding its topography is critical to avoiding nearby structures during surgical exploration. The nearby lower triangular space transmits the radial nerve, which is highly vulnerable to injury in fractures involving the middle third of the humerus, leading to a wrist drop. Furthermore, the adjacent quadrangular space transmits the [[axillary nerve]], which can be damaged by improper intramuscular injections into the deltoid muscle.

*Mnemonic for the contents of the posterior scapular intermuscular spaces:*
*   *Upper Triangular Space:* **C**ircumflex scapular vessels (**C**omes first alphabetically).
*   *Quadrangular Space:* **A**xillary nerve & **P**osterior circumflex humeral vessels (**A**pples & **P**ears).
*   *Lower Triangular Space:* **R**adial nerve & **P**rofunda brachii artery (**R**eally **P**rofessional).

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
