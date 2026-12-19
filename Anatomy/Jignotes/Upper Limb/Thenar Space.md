---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb
up: 324
---

# Thenar Space

The thenar space is one of the important fascial spaces located within the hand. It is a potential space situated under the outer (lateral) half of the hollow of the palm. Understanding its boundaries and communications is surgically important because it dictates the pathway for the spread of deep palmar infections.

> [!warning] Diagram Alert
> Cross-section of the hand showing the palmar spaces, specifically illustrating the boundaries of the thenar space, midpalmar space, and the intervening palmar septa

#### **Shape and Extent**
*   **Shape:** Triangular.
*   **Proximal Extent:** Reaches up to the distal margin of the [[flexor retinaculum]].
*   **Distal Extent:** Reaches up to the proximal transverse palmar crease.

#### **Boundaries of the Thenar Space**

| Boundary | Anatomical Structure(s) |
| :--- | :--- |
| **Anterior (Roof)** | • [[Palmar aponeurosis]] <br> • Short muscles of the thumb <br> • Flexor tendons of the index finger <br> • First lumbrical muscle |
| **Posterior (Floor)** | • Transverse head of the [[adductor pollicis]] muscle, |
| **Medial** | • Intermediate palmar septum, |
| **Lateral** | • Lateral palmar septum <br> • Tendon of the [[flexor pollicis longus]] enclosed within the [[radial bursa]], |

*Mnemonic to remember the Anterior Boundary (Roof) structures:* **"Index Fingers Love Short Thumbs"**
*   **I**ndex **F**inger flexor tendons
*   **L**umbrical (**First**)
*   **S**hort muscles of **T**humb
*   (All covered by the palmar aponeurosis)

#### **Communications**
Because fascial spaces are continuous with adjacent anatomical compartments, infections can easily track along these pathways:
*   **Proximally:** Communicates with the forearm space of Parona (deep space in the lower forearm).
*   **Distally:** Communicates with the fascial sheath of the first lumbrical, extending into the first web space via the first lumbrical canal.

#### **Applied Anatomy & Clinical Significance**
*   **Spread of Infection:** Infections originating from the index finger can track proximally through the first lumbrical canal and directly invade the thenar space. Swelling is usually localized to the outer half of the palm and the web of the thumb.
*   **Surgical Drainage:** If pus accumulates within the thenar space, it is safely drained by making a surgical incision in the first web space, directed posteriorly to avoid injuring vital neurovascular structures in the palm.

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
