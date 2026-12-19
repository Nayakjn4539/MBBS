---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 209
---

# Pharyngeal Membranes

### Development and Structure of Pharyngeal Membranes

The pharyngeal membranes (also known as closing membranes) are crucial embryological structures forming part of the pharyngeal apparatus in the developing head and neck region. They represent the precise anatomical locations where the outer ectodermal clefts meet the inner endodermal pouches.

#### Embryological Origin
Unlike many structures in the human body that are derived from one or two germ layers, the pharyngeal membranes are unique because they are composed of all three primary germ layers:
*   **Outer layer:** Derived from the surface ectoderm of the corresponding pharyngeal cleft.
*   **Middle layer:** Derived from the intervening [[intraembryonic mesoderm]] (which also contains [[neural crest cells]]).
*   **Inner layer:** Derived from the endoderm of the corresponding pharyngeal pouch.

Initially, there are four pairs of pharyngeal membranes in the developing embryo. 

> [!warning] Diagram Alert
> coronal section of the embryonic head and neck showing the pharyngeal arches, clefts, pouches, and the pharyngeal membranes where the clefts and pouches meet

### Fate and Derivatives of Pharyngeal Membranes

During embryogenesis, the fate of the pharyngeal membranes varies drastically depending on their anatomical position. Out of the four initial membranes, only the first pair persists and develops into a functional adult structure, while the remaining membranes regress.

| Pharyngeal Membrane | Embryological Fate | Adult Derivative |
| :--- | :--- | :--- |
| **First Pharyngeal Membrane** | Persists and undergoes further cellular differentiation. | [[Tympanic membrane]] (eardrum) |
| **Second Pharyngeal Membrane** | Obliterated by the overgrowth of the second pharyngeal arch. | None |
| **Third Pharyngeal Membrane** | Obliterated by the overgrowth of the second pharyngeal arch. | None |
| **Fourth Pharyngeal Membrane** | Obliterated by the overgrowth of the second pharyngeal arch. | None |

*Note: The rapid downward growth of the mesoderm from the second pharyngeal arch overgrows the 3rd, 4th, and 6th arches. This overgrowth completely buries the 2nd, 3rd, and 4th [[pharyngeal clefts]] (forming the temporary cervical sinus) and consequently obliterates their corresponding pharyngeal membranes.*

### The First Pharyngeal Membrane: Development of the Tympanic Membrane

The most clinically and anatomically significant derivative of the pharyngeal membranes is the tympanic membrane. It develops from the apposition of the first pharyngeal cleft (growing inward as the external acoustic meatus) and the first pharyngeal pouch (growing outward as the tubotympanic recess). 

Because it originates directly from the first pharyngeal membrane, the adult tympanic membrane distinctly retains the three-layered trilaminar structure:

1.  **Outer Cuticular Layer:** Formed by the ectoderm of the first pharyngeal cleft. This layer is continuous with the skin lining the external auditory canal.
2.  **Middle Fibrous Layer:** Formed by the mesoderm (and neural crest mesenchyme) situated between the pouch and the cleft. This provides the structural integrity and resilience of the eardrum.
3.  **Inner Mucous Layer:** Formed by the endoderm of the first pharyngeal pouch (specifically the tubotympanic recess). This layer is continuous with the respiratory mucosa of the [[middle ear cavity]].

> [!warning] Diagram Alert
> cross-section of the developing ear showing the first pharyngeal cleft forming the external acoustic meatus, the first pharyngeal pouch forming the tubotympanic recess, and the intervening first pharyngeal membrane developing into the tympanic membrane

#### Mnemonic for Tympanic Membrane Layers
To remember the germ layer origins of the tympanic membrane from outside to inside:
* **E**xternal = **E**ctoderm
* **M**iddle = **M**esoderm
* **IN**ternal = **EN**doderm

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
