---
status: pending
tags: []
subject: Anatomy
topic: Neuroanatomy
up: 933
---
# Neural Tube

### Embryogenesis and Formation of the Neural Tube (Neurulation)

The neural tube is the embryonic precursor to the central nervous system (CNS), comprising the brain and the [[Spinal cord]]. Its formation is a complex process known as neurulation, which occurs during the early weeks of embryonic development.

**Steps of Neurulation:**
1.  **Induction:** The underlying [[Notochord]] sends chemical signals to the overlying surface ectoderm, inducing it to thicken and differentiate into specialized neuroectoderm called the **neural plate**.
2.  **Invagination:** The neural plate depresses along its midline to form the **neural groove**.
3.  **Elevation:** The raised lateral edges of the neural groove form the **neural folds**.
4.  **Fusion:** The neural folds converge and fuse in the midline, a process that begins in the cervical region and proceeds both cranially and caudally. This complete fusion forms the **neural tube**.
5.  **Separation:** As the neural tube closes, it detaches from the overlying surface ectoderm. During this separation, a specialized group of neuroectodermal cells situated at the crest of the neural folds pinches off to form the [[Neural crest cells]], which migrate to form the peripheral nervous system (PNS) and various other structures.

> [!warning] Diagram Alert
> Flowchart showing the process of neurulation from the neural plate stage to the formation and separation of the neural tube and neural crest cells

---

### Neuropores and Their Closure

Before the neural tube is completely closed, its lumen temporarily communicates with the surrounding amniotic cavity through two open ends:
*   **Anterior (Cranial) Neuropore:** Located at the cephalic end. It closes approximately 2 to 3 days before the posterior neuropore.
*   **Posterior (Caudal) Neuropore:** Located at the caudal end. 

*Clinical Pearl:* The proper closure of these neuropores is highly dependent on maternal folate levels. Administration of folic acid before and during the first trimester of pregnancy significantly prevents neural tube defects.

---

### Histogenesis: Layers of the Neural Tube Wall

Initially, the wall of the neural tube consists of a single layer of pseudostratified columnar neuroepithelial cells. As these cells rapidly multiply, the wall differentiates into three distinct cellular zones (from the central lumen to the periphery):

1.  **Ependymal (Matrix) Zone:** 
    *   The innermost layer lining the central canal.
    *   These cells eventually differentiate into the ependymal cells that line the ventricles of the brain and the central canal of the spinal cord.
2.  **Mantle Zone:** 
    *   The middle layer formed by the migration of neuroblasts (developing neurons) from the matrix zone.
    *   This layer develops into the **gray matter** of the CNS.
3.  **Marginal Zone:** 
    *   The outermost layer consisting primarily of nerve fibers (axons) emerging from the neuroblasts in the mantle zone.
    *   These nerve fibers become myelinated (by oligodendrocytes), forming the **white matter** of the CNS.

---

### Alar and Basal Plates

Within the mantle zone of the developing spinal cord and brainstem, the gray matter is divided anatomically and functionally by a longitudinal groove on the inner lateral wall called the **sulcus limitans**.

*   **Alar Plate (Lamina):** Located *dorsal* to the sulcus limitans. It contains afferent (sensory) neuroblasts and forms the dorsal (posterior) gray horn of the spinal cord.
*   **Basal Plate (Lamina):** Located *ventral* to the sulcus limitans. It contains efferent (motor) neuroblasts and forms the ventral (anterior) gray horn of the spinal cord.

*Note:* The thin **roof plate** and **floor plate** connect the two sides dorsally and ventrally but do not contain neuroblasts; they serve primarily as pathways for crossing nerve fibers.

---

### Molecular Regulation of Neural Tube Development

The dorsoventral patterning of the neural tube is strictly regulated by specific signaling molecules and genes:
*   **Ventralization:** Sonic hedgehog (**SHH**) protein, secreted by the notochord and the floor plate, induces the formation of the ventral motor structures (Basal plate).
*   **Dorsalization:** Bone morphogenetic proteins (**BMP4** and **BMP7**), expressed by the non-neural ectoderm at the border of the neural plate, induce the formation of the dorsal sensory structures (Alar plate).

---

### Primary Subdivisions (Brain Vesicles)

Following closure, the cranial part of the neural tube undergoes disproportionate enlargement to form the brain, while the narrow caudal tubular part forms the spinal cord. The cranial portion initially forms three primary brain vesicles:

| Primary Vesicle | Secondary Vesicle | Adult Brain Derivatives | Associated Cavity |
| :--- | :--- | :--- | :--- |
| **[[Prosencephalon]]** (Forebrain) | Telencephalon | Cerebral hemispheres, Basal ganglia | Lateral ventricles |
| | Diencephalon | Thalamus, Hypothalamus, Epithalamus | Third ventricle |
| **Mesencephalon** (Midbrain) | Mesencephalon | Midbrain (Tectum, Tegmentum, Crus cerebri) | Cerebral aqueduct (of Sylvius) |
| **Rhombencephalon** (Hindbrain) | Metencephalon | Pons, Cerebellum | Upper part of Fourth ventricle |
| | Myelencephalon | Medulla oblongata | Lower part of Fourth ventricle |

> **Mnemonic for Primary Vesicles (Cranial to Caudal):** 
> **P**lease **M**ake **R**oom! 
> (**P**rosencephalon, **M**esencephalon, **R**hombencephalon)

---

### Clinical Anatomy: Neural Tube Defects (NTDs)

Failure of the neural tube to close properly during early embryogenesis results in congenital malformations known as Neural Tube Defects. 

*   **[[Anencephaly]]:** Failure of the *anterior neuropore* to close. The brain substance is exposed to the amniotic fluid and degenerates into an irregular mass. The cranial vault (skull cap) fails to form. This condition is incompatible with life.
*   **Spina bifida:** Failure of the *posterior neuropore* to close, or failure of the overlying vertebral arches to fuse.
    *   *Spina Bifida Occulta:* The mildest form, hidden by skin, often marked by a tuft of hair in the lumbosacral region. The spinal cord and meninges are intact.
    *   *Meningocele:* Protrusion of the meninges (pia and arachnoid) through the bony defect, forming a CSF-filled cyst.
    *   *Meningomyelocele:* A severe form where both the meninges and the spinal cord/nerve roots protrude through the defect.
*   **Rachischisis (Craniorachischisis):** A catastrophic failure of the entire neural tube to close, leaving the entire spinal cord exposed as a flattened, raw neural plate.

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
