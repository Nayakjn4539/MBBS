---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 266
---

# Development of Spinal Cord

The [[spinal cord]] develops from the elongated, caudal tubular part of the [[neural tube]], which is derived from the neuroectoderm. Development involves complex cellular proliferation, differentiation, and relative positional shifts within the vertebral canal.

#### 1. Histogenesis and Layers of the Neural Tube

Initially, the wall of the neural tube is composed of a single layer of pseudostratified columnar cells (the neuroepithelium). As development progresses, these cells rapidly multiply and differentiate, organizing the neural tube wall into three distinct zones from within outwards:

- **Ependymal layer (Matrix cell layer):**
  - The innermost layer lining the neural canal.
  - Its cells continue to divide and give rise to neuroblasts (future neurons) and glioblasts (future supporting cells).
  - It eventually forms the single-layered ciliated ependyma that lines the central canal of the adult spinal cord.
- **Mantle layer (Intermediate zone):**
  - The middle layer formed by the migration of neuroblasts and glioblasts from the ependymal layer.
  - This zone becomes highly cellular and ultimately forms the gray matter of the spinal cord.
- **Marginal layer (Outer zone):**
  - The outermost layer, which is initially devoid of cell bodies.
  - It contains the nerve processes (axons) growing out from the neuroblasts in the mantle layer, as well as axons descending from the brain and ascending from spinal ganglia.
  - With the subsequent myelination of these axons, this layer transforms into the white matter of the spinal cord.

> [!warning] Diagram Alert
> Transverse section of the developing neural tube showing the ependymal, mantle, and marginal layers

#### 2. Differentiation of the Mantle Layer (Gray Matter)

As the mantle layer proliferates, it grows unevenly, causing a longitudinal groove to appear on the inner lateral wall of the neural canal. This groove is called the \*\*sulcus limitans\*\*. It divides the mantle layer on each side into two functionally distinct plates:

- **Basal lamina (Basal plate):**
  - Located ventral to the sulcus limitans.
  - Contains predominantly motor (efferent) neuroblasts.
  - Forms the anterior gray column (ventral horn).
  - Its massive growth causes the paired basal laminae to bulge anteriorly, creating the anterior median fissure.
- **Alar lamina (Alar plate):**
  - Located dorsal to the sulcus limitans.
  - Contains predominantly sensory (afferent) neuroblasts.
  - Forms the posterior gray column (dorsal horn).
  - As the alar laminae enlarge, the dorsal part of the neural canal is obliterated, forming the posterior median septum. The un-obliterated ventral portion of the canal remains as the definitive central canal.
- **Lateral gray column (Lateral horn):**
  - In the thoracolumbar (T1-L2) and sacral (S2-S4) regions, neuroblasts accumulate between the alar and basal laminae to form the lateral horn, housing autonomic neurons.

> **Mnemonic:**
> **SAME DAVE**
> **S**ensory = **A**fferent, **M**otor = **E**fferent.
> **D**orsal = **A**fferent (Alar plate), **V**entral = **E**fferent (Basal plate).

#### 3. Functional Columns of the Spinal Cord

The neuroblasts within the alar and basal laminae arrange themselves into longitudinal functional columns.

| Lamina/Plate                         | Functional Column                       | Origin & Destination                                                       | Function                                                                              |
| :----------------------------------- | :-------------------------------------- | :------------------------------------------------------------------------- | :------------------------------------------------------------------------------------ |
| **Alar lamina** (Sensory/Dorsal) | **General somatic afferent (GSA)**  | Receives impulses from spinal ganglia (from skin, joints, muscles).    | Exteroceptive and proprioceptive sensations.                                          |
|                                      | **General visceral afferent (GVA)** | Receives impulses from viscera and blood vessels.                          | Interoceptive sensations.                                                             |
| **Basal lamina** (Motor/Ventral) | **General visceral efferent (GVE)** | Lateral gray horn (T1-L2, S2-S4); fibers project to autonomic ganglia. | Innervates smooth muscle, cardiac muscle, and glands (Sympathetic & Parasympathetic). |
|                                      | **General somatic efferent (GSE)**  | Anterior gray horn; fibers project directly to target.                 | Innervates skeletal muscles (derived from somites).                                   |

#### 4. Positional Changes of the Spinal Cord

In early embryonic life, the spinal cord and the vertebral column grow at the same rate. However, as fetal development progresses, the vertebral column and the dura mater lengthen much more rapidly than the spinal cord. This differential growth results in the apparent "ascent" or recession of the spinal cord within the vertebral canal.

- **3rd Month of Intrauterine life (IUL):** The spinal cord extends the entire length of the embryo. Spinal nerves exit their corresponding intervertebral foramina horizontally.
- **At Birth:** The lower end of the spinal cord is drawn upward and lies at the level of the 3rd lumbar vertebra (L3 vertebra).
- **In Adulthood:** The spinal cord terminates at the lower border of the 1st lumbar vertebra (L1 vertebra) or the upper border of the L2 vertebra, tapering into the conus medullaris.

**Anatomical and Clinical Consequences of the Positional Shift:**

1.  **Formation of the Cauda Equina:** Because the spinal cord is shorter than the vertebral canal, the lower lumbar, sacral, and coccygeal nerve roots must course obliquely and almost vertically downwards to reach their respective exit foramina. This leash of nerve roots resembles a horse's tail, hence the name cauda equina.
2.  **Formation of the Filum Terminale:** As the spinal cord retracts upwards, the pia mater remains attached to the coccyx. This thread-like extension of pia mater forms the filum terminale, which anchors the cord inferiorly.
3.  **Clinical Relevance ([[Lumbar Puncture]]):** Because the adult spinal cord ends at L1, a spinal tap (lumbar puncture) can be safely performed below this level (usually in the L3-L4 or L4-L5 interspace) to extract [[cerebrospinal fluid]] from the subarachnoid space without the risk of piercing the spinal cord.

> [!warning] Diagram Alert
> Sagittal sections comparing the position of the spinal cord and spinal nerves relative to the vertebral column at the 3rd month of fetal development, at birth, and in an adult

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
