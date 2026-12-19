---
status: pending
tags: []
subject: Anatomy
topic: Thorax Bones
up: 437
---

# Costotransverse Joint

The costotransverse joint is a synovial joint that connects a specific portion of a rib to the corresponding vertebra in the thoracic spine. It plays a critical role in the mechanics of the thoracic cage during respiration.

#### Articulating Surfaces
*   **Costal component:** The articular facet located on the tubercle of a typical rib.
*   **Vertebral component:** The facet on the anterior surface of the transverse process of the corresponding thoracic vertebra. 

*Note on Exceptions:* The 11th and 12th ribs are atypical and lack a tubercle. Therefore, they **do not** form costotransverse joints and lack an articular facet on the transverse process.

> [!warning] Diagram Alert
> articular surfaces and ligaments of a typical costotransverse joint showing superior inferior and lateral costotransverse ligaments

#### Ligaments of the Costotransverse Joint
The joint is enveloped by a [[capsular ligament]] and heavily stabilized by three primary costotransverse ligaments:

1.  **Superior costotransverse ligament**: Consists of two laminae. It extends upward from the crest on the neck of the rib to the transverse process of the vertebra directly *above* it.
2.  **Inferior costotransverse ligament** (often referred to simply as the costotransverse ligament): Passes from the posterior surface of the neck of the rib directly to the transverse process of its *own* corresponding vertebra.
3.  **Lateral costotransverse ligament**: Connects the lateral non-articular part of the tubercle of the rib to the tip of the transverse process of its *own* corresponding vertebra.

> **Mnemonic:** 
> To remember the three main ligaments stabilizing this joint, think of the rib saying **"S.I.L."** (sill) as it rests on the spine:
> **S**uperior costotransverse 
> **I**nferior costotransverse
> **L**ateral costotransverse

#### Morphological Variations and Respiratory Movements
The morphology of the costotransverse joint changes depending on the level of the thoracic cavity, directly dictating the type of respiratory movement the ribs can perform.

| Feature | Upper Costotransverse Joints | Lower Costotransverse Joints |
| :--- | :--- | :--- |
| **Ribs Involved** | Upper ribs | Lower typical ribs |
| **Shape of Facets** | Concave facets on the transverse processes | Flattened facets on the transverse processes |
| **Type of Movement** | Rotatory movement | Gliding movement |
| **Respiration Effect** | Produces the pump-handle movement | Produces the bucket-handle movement |
| **Dimension Increased** | Anteroposterior diameter of the thorax | Transverse diameter of the thorax |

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
