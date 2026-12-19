---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Nerve
up: 866
---

# Nerve to Quadratus Femoris

### Root Value and Origin
The **Nerve to Quadratus Femoris** is a motor and articular branch arising from the [[sacral plexus]]. 
*   **Root Value:** Ventral divisions of the anterior (ventral) rami of **L4, L5, and S1** spinal nerves. 

### Course and Relations
The nerve follows a deep, protected course through the gluteal region:
*   **Exit from Pelvis:** It leaves the pelvic cavity and enters the gluteal region by passing through the greater sciatic foramen. 
*   **Relation to Piriformis:** It emerges *below* the piriformis muscle.
*   **Deep Course:** It descends vertically resting directly on the ischium. During this descent, it lies on a deeper plane (anterior) to the [[sciatic nerve]], the superior gemellus, the tendon of the obturator internus, and the inferior gemellus.
*   **Termination:** It continues downwards to terminate by sinking into the deep (anterior) surface of the quadratus femoris muscle.

> [!warning] Diagram Alert
> Posterior view of the deep gluteal region showing the course of the nerve to quadratus femoris emerging below the piriformis and running deep to the gemelli and obturator internus

### Branches and Distribution
The nerve provides both muscular and articular branches:

#### 1. Muscular Branches
*   **Quadratus Femoris:** It provides the sole motor supply to the quadratus femoris muscle (a strong lateral rotator of the thigh).
*   **Inferior Gemellus:** As it descends deep to the gemelli, it gives off a twig to supply the inferior gemellus muscle.

#### 2. Articular Branches
*   **[[Hip joint]]:** As it descends over the posterior aspect of the hip joint, it gives off an articular branch to supply the posterior joint capsule.

### Summary Table

| Feature | Description |
| :--- | :--- |
| **Origin** | Ventral divisions of ventral rami (L4, L5, S1) |
| **Foramen of Exit** | Greater sciatic foramen (below piriformis) |
| **Major Relations** | Deep to sciatic nerve, gemelli, and obturator internus tendon |
| **Motor Supply** | Quadratus femoris, Inferior gemellus |
| **Sensory/Articular Supply** | Hip joint |

### Mnemonic
To remember the structures supplied by the Nerve to Quadratus Femoris, remember "**Q**uiet **I**ce **H**ockey":
*   **Q**uadratus femoris
*   **I**nferior gemellus
*   **H**ip joint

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
