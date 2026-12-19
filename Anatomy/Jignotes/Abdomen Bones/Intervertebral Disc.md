---
status: pending
tags: []
subject: Anatomy
topic: Abdomen Bones
up: 543
---

# Intervertebral Disc

### Structure and Function
The intervertebral disc forms a secondary cartilaginous joint between the bodies of adjacent vertebrae. These discs are responsible for giving shape to the vertebral column and act as remarkable shock-absorbers or buffers, likened to a 'coiled up spring'. 

The intervertebral disc is absent between the first cervical vertebra (atlas) and the second cervical vertebra (axis). 

### Anatomical Components
Each intervertebral disc consists of three distinct parts,:

**1. Annulus Fibrosus**
*   This is the peripheral part of the disc.
*   It is made up of a narrower outer zone of collagenous fibers and a wider inner zone of fibrocartilage. 
*   The laminae form incomplete collars that are convex downwards and dovetail into one another at obtuse angles. 
*   Its outer collagenous fibers blend firmly with the anterior and posterior longitudinal ligaments of the vertebral column.

**2. Nucleus Pulposus**
*   This is the central, gel-like part of the disc.
*   It is highly elastic and acts as a central pivot or ball-bearing, distributing compressive forces evenly across the disc.

**3. Vertebral End-Plates**
*   Two cartilaginous plates lie one above and the other below the nucleus pulposus, separating the disc from the adjacent vertebral bodies.

| Component | Location | Composition/Feature |
| :--- | :--- | :--- |
| **Annulus Fibrosus** | Peripheral | Outer collagenous zone, inner fibrocartilage zone; blends with longitudinal ligaments. |
| **Nucleus Pulposus** | Central | Semi-fluid, highly elastic core. |
| **Vertebral End-Plates** | Superior and Inferior | Cartilaginous plates interfacing with the vertebral body. |

### Histology and Nutrition
*   **Tissue Type:** The disc is primarily composed of white fibrocartilage, which contains wavy bundles of type 1 collagen fibers.
*   **Blood Supply:** Normal discs are essentially avascular. They are completely dependent for their nutrition on the diffusion of nutrients and oxygen from the vertebral bone beneath the adjacent end-plates and from the peripheral annulus.

### Embryological Development
*   The intervertebral disc is formed at the center of the developing somite.
*   The embryonic [[notochord]] disappears in the region of the vertebral bodies but expands in the region of the intervertebral discs to specifically form the adult nucleus pulposus. 

> [!warning] Diagram Alert
> A cross-sectional and sagittal view of a lumbar vertebra showing the concentric rings of the annulus fibrosus, the central nucleus pulposus, and its relationship with the posterior longitudinal ligament and spinal nerve roots.

### Clinical Anatomy
**Age-Related Changes**
In young adults, the discs are very strong and resilient. However, with advancing age, the nucleus pulposus becomes smaller, loses its water content, and is gradually replaced by fibrocartilage. Simultaneously, the collagen fibers of the annulus degenerate, meaning the annulus cannot always effectively contain the nucleus pulposus under stress.

**Intervertebral Disc Prolapse (Herniation)**
After the second decade of life, degenerative changes set in, resulting in weakness of the annulus fibrosus. When subjected to strain (like sudden bending or lifting), the annulus fibrosus may rupture, leading to the prolapse or herniation of the nucleus pulposus.
*   **Lumbar Region:** Prolapse is extremely common in the lower lumbar region (e.g., L4-L5 or L5-S1). The herniation usually occurs posterolaterally, narrowing the intervertebral foramen and compressing the exiting nerve roots. This compression of the sciatic nerve roots produces a radiating pain down the back of the thigh and leg, clinically known as sciatica.
*   **Cervical Region:** Prolapse also frequently occurs at the lower cervical spine (commonly C5-C6 or C6-C7), pressing on the C6 or C7 nerve roots. This causes severe pain and numbness radiating along the lateral side of the forearm and hand.

> **Mnemonic for Disc Herniation Direction:** 
> **P**rolapsed **D**iscs **P**refer **L**ateral!
> (**P**osterior-**L**ateral is the most common direction for a disc herniation because the strong Posterior Longitudinal Ligament blocks direct posterior herniation, forcing the jelly-like nucleus pulposus out to the weaker sides.)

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
