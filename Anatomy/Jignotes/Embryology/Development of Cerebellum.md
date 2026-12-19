---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 271
---

# Development of Cerebellum

### Embryological Origin and Primordia
The [[cerebellum]] develops from the dorsolateral part of the alar lamina of the metencephalon, which is a subdivision of the [[rhombencephalon]] (hindbrain vesicle). 
* The specific embryological structure that gives rise to the cerebellum is the rhombic lip (dorsal rhombomere 1).
* Initially, there are two lateral primordia (right and left) that extend medially within the roof plate of the metencephalon to eventually fuse across the midline.

> [!warning] Diagram Alert
> sequential developmental stages showing the right and left rhombic lips fusing in the midline over the fourth ventricle

### Gross Morphological Development
As the cerebellar primordia fuse and grow, they undergo a process of structural organization and folding:
* **Formation of major divisions:** By the 12th week of intrauterine life, the fused structure forms a dumbbell-shaped swelling over the [[fourth ventricle]]. The narrow midline portion becomes the vermis, and the expanded lateral portions become the cerebellar hemispheres.
* **Intraventricular vs. Extraventricular Growth:** Initially, the developing cerebellum bulges into the cavity of the fourth ventricle (intraventricular part). However, as development progresses, the extraventricular part grows much more rapidly, ultimately constituting almost the entire adult organ.
* **Appearance of Fissures:** During the 3rd to 4th month, transverse grooves appear on the dorsal surface, which will become the characteristic fissures. 
    * The **posterolateral fissure** is the first to appear, separating the flocculonodular lobe from the rest of the cerebellum (the corpus cerebelli).
    * The **primary fissure** (fissura prima) appears later to divide the corpus cerebelli into the anterior and posterior lobes. 

### Morphological and Phylogenetic Subdivisions
The development of the cerebellum follows an evolutionary sequence, splitting into three distinct phylogenetic regions.

| Subdivision | Order of Development | Components Included |
| :--- | :--- | :--- |
| **Archicerebellum** | Earliest | Flocculonodular lobe and lingula |
| **Paleocerebellum** | Intermediate | Splits the archicerebellum; mainly constitutes the anterior lobe (except lingula) and the pyramid and uvula of the vermis |
| **Neocerebellum** | Latest | Develops in the center of the paleocerebellum; forms the largest part of the cerebellum (posterior lobe except pyramid and uvula) |

### Histogenesis of the Cerebellum
The cellular development of the cerebellar cortex and the deep [[cerebellar nuclei]] follows a highly structured, multiphasic migration pattern. Initially, the cerebellar wall consists of the standard neural tube layers: the neuroepithelial (matrix) layer, the mantle layer, and the marginal layer.

#### 1. Formation of the External Granular Layer
* Some neuroblasts from the mantle layer migrate outward into the marginal zone to form the **external granular layer** (external germinative layer).
* The cells in this superficial layer actively proliferate, driving the expansion and intense folding of the cerebellar surface into folia.

#### 2. "Outside-In" Migration and Cortical Layering
* Unlike the cerebral cortex (which develops inside-out), the cerebellar cortex uniquely features an "outside-in" migration. 
* Cells from the external granular layer migrate inward (ventriculopetally) through the developing cortex to form the definitive **internal granular layer**.
* The Purkinje cells are produced by the ventricular zone and migrate outward to align in a single monolayer—the **[[Purkinje cell layer]]**—sandwiched between the molecular and granular layers.

#### 3. Formation of the Deep Cerebellar Nuclei
* The neuroblasts of the mantle layer that *do not* migrate into the cortex remain deep within the developing white matter.
* These cells differentiate into the four deep **cerebellar nuclei**.

**Mnemonic to remember the deep cerebellar nuclei (from lateral to medial):**
* **D**on't **E**at **G**reasy **F**ood
* **D**entate, **E**mboliform, **G**lobose, **F**astigial

> [!warning] Diagram Alert
> flowchart showing the histogenesis of the cerebellar cortex including the migration of granule cells from the external granular layer inward to the internal granular layer

### Development of the Cerebellar Peduncles
The connections of the cerebellum to the brainstem form three distinct paired bundles called [[cerebellar peduncles]]:
1. **Superior cerebellar peduncle (Brachium conjunctivum):** Formed chiefly by efferent axons growing *out* of the deep [[dentate nucleus]] towards the midbrain and thalamus.
2. **Middle cerebellar peduncle (Brachium pontis):** Formed by afferent axons growing *into* the cerebellum from the pontine nuclei.
3. **Inferior cerebellar peduncle (Restiform body):** Formed by afferent fibers growing into the cerebellum from the [[spinal cord]] and the [[medulla oblongata]].

### Applied Embryology and Clinical Anatomy
* **Arnold-Chiari Malformation:** A congenital defect involving the herniation of the cerebellar tonsils and the medulla oblongata inferiorly through the foramen magnum into the vertebral canal. It is frequently associated with [[hydrocephalus]] and meningomyelocele.
* **Dandy-Walker Syndrome:** A developmental anomaly involving the fourth ventricle and cerebellum, characterized by agenesis or hypoplasia of the cerebellar vermis, cystic enlargement of the fourth ventricle, and an enlarged posterior cranial fossa.
* **Rett Syndrome:** A severe neurodevelopmental pathology characterized by the loss of Purkinje cells, overall cerebellar atrophy, and gliosis of the molecular and granular layers.
* **General Cerebellar Dysfunction:** Disruption in cerebellar development or adult lesions results in lack of coordination, ataxia, [[dysmetria]], and intention tremors.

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
