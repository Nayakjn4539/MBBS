---
status: pending
tags: []
subject: Anatomy
topic: Vertebral Bones
up: 1068
---
# Zygapophyseal Joint

### Zygapophyseal Joint (Facet Joint)

The Zygapophyseal joint (commonly referred to in clinical practice as the facet joint) is a paired articulation located between the adjacent vertebrae of the vertebral column. These joints connect the vertebral arches and play a critical role in guiding and constraining spinal movements.

#### Classification and Structure
*   **Joint Type:** They are classified as plane Synovial joints. 
*   **Articulating Surfaces:** The joint is formed by the articulation between the superior articular process of one vertebra and the inferior articular process of the vertebra directly above it.
*   **Articular Cartilage:** The opposing articular facets are covered by a layer of smooth hyaline cartilage.
*   **Joint Capsule:** Each joint is enclosed by a fibrous capsule that is lined internally by a synovial membrane. 
*   **Intracapsular Structures:** In certain regions, particularly the lumbar spine, the joints contain specialized intra-articular structures such as subcapsular fat pads and 'meniscoid' structures. These meniscoid structures can be collagenous, fibroadipose, or purely adipose, and they project into the crevices between non-congruent articular surfaces to help cushion the joint and distribute synovial fluid.

#### Regional Variations
The shape and orientation of the articular facets strictly determine the types of movements permitted in each specific region of the vertebral column. 

| **Spinal Region** | **Orientation of Superior Articular Facets** | **Primary Permitted Movements** |
| --- | --- | --- |
| **Cervical** | Flat, directed backwards and upwards. | Allows a wide range of movements, including flexion, extension, and rotation. |
| **Thoracic** | Flat, directed vertically and facing backwards. | Facilitates rotatory movements (twisting) but strictly limits flexion and extension. |
| **Lumbar** | Concave, directed posteromedially. | Permits flexion and extension while strongly resisting horizontal gliding (shear) movements and axial rotation. |

*Mnemonic to remember primary regional movements based on facet orientation:*
**C**ervical = **C**omprehensive (Flexion, Extension, Rotation)
**T**horacic = **T**wist (Rotation)
**L**umbar = **L**ean (Flexion and Extension)

#### Biomechanics and Functions
*   **Movement Guidance:** The facet joints dictate the direction and range of motion available at each vertebral level.
*   **Load Bearing and Stability:** While the intervertebral discs bear the majority of compressive loads, the zygapophyseal joints stabilize the vertebral column by resisting horizontal shear forces and excessive axial rotation. 

#### Clinical Anatomy
*   **Proximity to Spinal Nerves:** The zygapophyseal joints form the posterior boundary of the Intervertebral foramen. 
*   **Osteoarthritis (Spondylosis):** Degenerative changes in these joints with advancing age can lead to the formation of tiny bony projections known as Osteophytes. Because of their close anatomical relationship to the intervertebral foramina, these osteophytes can impinge on or compress the exiting spinal nerve roots, causing localized or radiating radicular pain (e.g., sciatica).
*   **Trauma and Subluxation:** Traumatic forces can cause subluxation (partial dislocation) or fracture of the facet joints. Such injuries compromise the intervertebral foramina and potentially the spinal canal itself, putting neural structures at severe risk.

> [!warning] Diagram Alert
> sagittal and transverse views showing the articulation of superior and inferior articular processes forming the zygapophyseal joint and its relationship to the intervertebral foramen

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
