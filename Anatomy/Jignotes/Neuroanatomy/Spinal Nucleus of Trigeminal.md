---
status: pending
tags: []
subject: Anatomy
topic: Neuroanatomy
up: 977
---
# Spinal Nucleus of Trigeminal

### Spinal Nucleus of the Trigeminal Nerve

The [[Trigeminal nerve]] (Cranial Nerve V) provides the major sensory innervation to the face and motor innervation to the muscles of mastication. The spinal nucleus of the trigeminal nerve is a major sensory nucleus primarily responsible for relaying pain and temperature sensations from the orofacial region.

#### Location and Extent
*   **Superior Boundary:** It is continuous superiorly with the main sensory nucleus of the trigeminal nerve in the pons.
*   **Inferior Boundary:** It extends inferiorly through the entire length of the [[Medulla oblongata]] and reaches into the upper part of the spinal cord, descending as far as the C2 segment.
*   **Surface Landmark:** In the lower part of the medulla, the nucleus and its overlying tract produce a surface elevation lateral to the fasciculus cuneatus known as the *tuberculum cinereum*.

#### Functional Column
*   It belongs to the **General somatic afferent (GSA)** functional column.
*   **Primary Function:** It mediates sensations of *pain and temperature* from the skin of the face, mucous membranes of the oral and nasal cavities, and related facial structures. 

> [!warning] Diagram Alert
> transverse section of medulla oblongata showing the location of the spinal nucleus and tract of the trigeminal nerve

#### Subdivisions of the Spinal Nucleus
The spinal nucleus is longitudinally divided into three distinct parts based on the origin of the sensory impulses they receive. This rostrocaudal arrangement is often referred to as the "onion-skin" pattern of facial sensory representation.

| Subdivision | Location within the Nucleus | Source of Sensory Impulses |
| :--- | :--- | :--- |
| **Pars Oralis** | Most rostral (superior) part | Receives impulses from the perioral region (around the mouth). |
| **Pars Interpolaris** | Middle part | Receives impulses from the cheek region. |
| **Pars Caudalis** | Most caudal (inferior) part | Receives impulses of pain and temperature from the forehead and peripheral face. |

> **Mnemonic:** To remember the rostrocaudal arrangement of the facial areas represented in the nucleus (from Pars Oralis to Pars Caudalis), remember: **"Mouth, Cheek, Forehead"** -> **MCF** (My Cool Face!).

#### Somatotopic Organization (Nerve Divisions)
The fibers of the three anatomical divisions of the trigeminal nerve terminate in a specific inverted somatotopic order within the spinal nucleus.

| Trigeminal Division | Area of Termination in the Spinal Nucleus |
| :--- | :--- |
| **Ophthalmic Nerve (V1)** | Terminates in the *inferior* (caudal) part. |
| **Maxillary Nerve (V2)** | Terminates in the *middle* part. |
| **Mandibular Nerve (V3)** | Terminates in the *superior* (rostral) part. |

#### Neural Pathway
1. **First-Order Neurons:** Cell bodies are located in the trigeminal (Gasserian) ganglion. Their central processes descend into the brainstem to form the *spinal tract of the trigeminal nerve*, which lies superficial to the spinal nucleus. 
2. **Second-Order Neurons:** These fibers synapse within the spinal nucleus. 
3. **Decussation:** Axons of the second-order neurons cross the midline to the opposite side and ascend as the trigeminal lemniscus (ventral trigeminothalamic tract).
4. **Third-Order Neurons:** The fibers terminate in the **[[Ventral posteromedial nucleus]] (VPM)** of the thalamus, which then projects to the primary sensory cortex (postcentral gyrus).

#### Clinical Anatomy
*   **Lateral medullary syndrome (Wallenberg's Syndrome):** This condition is caused by the occlusion of the Posterior Inferior Cerebellar Artery (PICA). The ischemia damages the laterally situated spinal nucleus and tract of the trigeminal nerve, resulting in the characteristic *ipsilateral* loss of pain and temperature sensation on the face. (This is accompanied by contralateral loss of pain and temperature in the body due to spinothalamic tract involvement).
*   **Foville's and Raymond Syndromes:** Vascular or structural lesions involving the pontomedullary junction can damage the spinal nucleus of the trigeminal nerve, similarly causing ipsilateral facial pain and temperature loss.
*   **Medullary Tractotomy:** For patients suffering from severe, intractable facial pain (e.g., severe trigeminal neuralgia), a surgical procedure called medullary tractotomy may be performed. This involves sectioning the spinal tract of the trigeminal nerve, which is situated very superficially in the medulla, to permanently block the pain pathways.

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
