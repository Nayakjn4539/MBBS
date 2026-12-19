---
status: pending
tags: []
subject: Physiology
topic: Image-Forming Mechanism Of Eye
up: 1411
---

# Near Point of Vision

The **near point of vision** is the closest distance from the eye at which an object can be brought into sharp, clear focus on the [[retina]] through maximal [[accommodation]]. It represents the absolute limit of the eye's ability to increase its refractive power for near viewing.

### **Mechanism of Near Vision (Near Response)**

When a person shifts their gaze from a distant object to a near object, a coordinated physiological process known as the **[[accommodation reflex]]** (or near response) is triggered. This response ensures that the diverging light rays from a close object are bent adequately to form a focused image on the retina.

> [!warning] Diagram Alert
> mechanism of the accommodation reflex showing ciliary muscle contraction, increased lens convexity, pupillary constriction, and ocular convergence

The accommodation reflex consists of a classic triad:

| Component of Reflex | Physiological Mechanism | Purpose |
| :--- | :--- | :--- |
| **Increased [[Lens]] Convexity** | The [[Uveal Tract#Ciliary Muscle\|ciliary muscle]] contracts, which paradoxically relaxes the tension on the suspensory ligaments. The elastic lens bulges and becomes more convex. | Increases the refractive power of the eye to focus diverging light rays from near objects directly onto the retina. |
| **Pupillary Constriction** | Coordinated parasympathetic stimulation causes a mild degree of pupillary constriction. | Eliminates divergent peripheral light rays, reducing optical spherical aberration and increasing the depth of focus. |
| **Convergence** | The medial rectus muscles contract, causing the eyes to turn inward toward the midline. | Keeps the image of the near object perfectly aligned on the fovea centralis of both eyes, preventing diplopia (double vision). |

> **Mnemonic:** 
> To remember the triad of the near response, remember the **"3 C's of Near Vision"**:
> *   **C**onvexity of the lens increases (Accommodation)
> *   **C**onstriction of the pupil (Miosis)
> *   **C**onvergence of the eyes

### **Clinical Application: [[Presbyopia]]**

As individuals age, the physiological ability to alter lens shape deteriorates, profoundly affecting the near point of vision. 

*   **Pathophysiology**: Over time, the lens gradually loses its natural elasticity and becomes stiffer. Consequently, the ciliary muscle's contraction can no longer allow the lens to bulge adequately. 
*   **Clinical Presentation**: The near point of vision progressively recedes further away from the eye (e.g., to about 28 cm or further). The patient experiences significant difficulty in focusing on close-up tasks, such as reading, writing, or threading a needle.
*   **Management**: Presbyopia is corrected by placing an artificial convex lens in front of the eye to supplement the lost refractive power for near work. These are commonly prescribed in the form of **bifocal lenses**, which contain a lower convex segment for near vision and an upper segment for distance vision, so the patient does not need to repeatedly take off their glasses when changing their focus.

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
