---
status: pending
tags: []
subject: Physiology
topic: Movements Of The Eye
up: 1442
---

# Extraocular Muscles

### Functional Anatomy of Extraocular Muscles

The human eye is directed toward visual targets by six externally attached extraocular muscles. These muscles are organized into three agonist-antagonist pairs that allow the eyeball to rotate around three distinct axes: the vertical axis, the horizontal axis, and the torsional axis.

#### Muscle Pairs and Axes of Rotation
*   **Medial and Lateral Recti:** Control movement about the vertical axis (side-to-side movements).
*   **Superior and Inferior Recti:** Generate movement primarily about the horizontal axis and torsional axis.
*   **Superior and Inferior Obliques:** Generate movement primarily about the horizontal axis and torsional axis.

> [!warning] Diagram Alert
> A schematic showing the extraocular muscles of the eye and their axes of rotation

---

### Innervation of the Extraocular Muscles

The movement of the eyeball is controlled by three cranial nerves: the oculomotor nerve (CN III), the trochlear nerve (CN IV), and the abducens nerve (CN VI). 

**Mnemonic for Innervation:**
> **LR6 SO4 Rest 3**
> *   **L**ateral **R**ectus is innervated by CN **6** (Abducens nerve).
> *   **S**uperior **O**blique is innervated by CN **4** (Trochlear nerve).
> *   All **Rest** are innervated by CN **3** (Oculomotor nerve).

Most motor neurons innervating these muscles exhibit spontaneous activity when the eye is looking straight ahead (primary position).

---

### Actions of the Extraocular Muscles

The specific action of each muscle depends strongly on the current position of the eye. 

| Muscle | Primary Action based on Eye Position | Innervation |
| :--- | :--- | :--- |
| **Medial Rectus** | Adducts the eye (turns eye inward) | Oculomotor nerve (CN III) |
| **Lateral Rectus** | Abducts the eye (turns eye outward) | Abducens nerve (CN VI) |
| **Superior Rectus** | Elevates the abducted eye | Oculomotor nerve (CN III) |
| **Inferior Rectus** | Depresses the abducted eye | Oculomotor nerve (CN III) |
| **Superior Oblique** | Depresses the adducted eye | Trochlear nerve (CN IV) |
| **Inferior Oblique** | Elevates the adducted eye | Oculomotor nerve (CN III) |

---

### Types of Eye Movements

Because the eyeball faces no external mechanical loads that must be compensated for, its movements are relatively simple and are grouped into distinct, specialized types controlled by specific neural circuitry:
*   **[[Saccades]]**: Rapid, jerky, and preplanned ballistic movements that cause the eyes to jump from one visual target to the next (e.g., when reading or scanning a scene).
*   **Smooth Pursuit**: Tracking movements that keep the fovea locked on a moving target. 

---

### Applied Physiology and Abnormalities

*   **[[Diplopia]]**: Any abnormality or weakness in the extraocular muscles or their innervation leads to misalignment of the visual axes, resulting in double vision (diplopia).
*   **[[Nystagmus]]**: An involuntary, rhythmical, and oscillatory movement of the eyeball. 
    *   *Mechanism:* It typically consists of a slow phase in one direction followed by a fast (saccadic) phase in the opposite direction.
    *   *Pathology:* While it can be driven by normal sensory stimulation (like rotation), persistent nystagmus at rest generally indicates dysfunction within the [[vestibular apparatus]], brainstem, or [[cerebellum]].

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
