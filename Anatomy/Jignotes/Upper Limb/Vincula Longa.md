---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb
up: 317
---

# Vincula Longa

### Structure and Location
* The vincula longa (singular: vinculum longum) are specialized, thread-like bands of connective tissue located within the digits of the upper limb.
* They are intimately associated with the flexor tendons of the hand, specifically serving the [[flexor digitorum superficialis]] and [[flexor digitorum profundus]] tendons.
* Anatomically, they act as a specialized [[mesentery]] that tethers the flexor tendons to the underlying [[phalanges]].
* They pair with the shorter, broader [[vincula brevia]] to anchor and nourish the tendons as they glide.

### Functional Significance
* **Vascular Supply:** The primary role of the vincula longa is to serve as a conduit for tiny [[blood vessels]] that supply the otherwise poorly vascularized flexor tendons. 
* **Healing and Nutrition:** Because tendons lack a robust internal blood supply, the vascular network carried by the vincula longa and vincula brevia is highly critical. Without these mesentery-like structures, the tendons would be entirely dependent on synovial fluid diffusion, which could lead to poor healing following a tendon injury.

### Comparison: Vincula Longa vs. Vincula Brevia

| Feature | Vincula Longa | Vincula Brevia |
| :--- | :--- | :--- |
| **Morphology** | Long, narrow, and thread-like bands | Short, broad, and triangular bands |
| **Core Function** | Act as a mesentery carrying blood vessels to the flexor tendons | Act as a mesentery carrying blood vessels to the flexor tendons |
| **Associated Tendons** | Flexor digitorum superficialis and profundus | Flexor digitorum superficialis and profundus |

> [!warning] Diagram Alert
> Lateral cross-section of a digit showing the flexor digitorum superficialis and profundus tendons, highlighting the thread-like vincula longa and the stout vincula brevia acting as a mesentery to connect the tendons to the phalanges

### Mnemonic
To easily remember the morphological difference between the two types of vincula:
***"Longa is Long, Brevia is Brief"***
* **Longa:** *Longer*, thread-like structures reaching further along the tendon length.
* **Brevia:** *Brief* (short) and stout structures located right near the tendon insertions.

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
