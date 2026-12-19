---
status: pending
tags: []
subject: Anatomy
topic: Neuroanatomy
up: 932
---
# Devlopment of Nervous System

### Embryological Origins and Neurulation

The nervous system develops primarily from a specialized surface ectoderm known as the neuroectoderm. 

*   At the beginning of the third week of development, the underlying [[Notochord]] provides signals that induce the overlying ectoderm to thicken, forming the neural plate.
*   The neural plate invaginates along its central axis to form a longitudinal depression called the neural groove, flanked by raised lateral edges called the neural folds.
*   These neural folds gradually approximate and fuse in the midline to form the [[Neural tube]]. This process, termed neurulation, begins in the cervical region and extends both cranially and caudally.
*   The tube temporarily remains open at its cranial and caudal ends, forming the anterior (cranial) and posterior (caudal) neuropores.
*   The anterior neuropore closes 2-3 days before the closure of the posterior neuropore, which typically completes by the 28th day of gestation.

### Derivatives of the Neural Tube

The cranial part of the neural tube undergoes rapid enlargement to form the brain, while the narrower caudal tubular part forms the [[Spinal cord]].

**Brain Vesicles and Adult Derivatives**
During early development, the cranial end of the neural tube exhibits three primary dilatations (vesicles) which further divide into five secondary vesicles. 

| Primary Vesicle | Secondary Vesicle | Adult Brain Derivatives | Associated Cavity (Ventricle) |
| :--- | :--- | :--- | :--- |
| [[Prosencephalon]] (Forebrain) | Telencephalon | Cerebral hemispheres, basal ganglia | Lateral ventricles |
| | Diencephalon | Thalamus, hypothalamus, epithalamus, pineal gland | Third ventricle |
| Mesencephalon (Midbrain) | Mesencephalon | Midbrain (tectum, tegmentum, crus cerebri) | Cerebral aqueduct of Sylvius |
| Rhombencephalon (Hindbrain) | Metencephalon | Pons, cerebellum | Upper part of Fourth ventricle |
| | Myelencephalon | Medulla oblongata | Lower part of Fourth ventricle |

> [!warning] Diagram Alert
> flowchart showing the division of primary brain vesicles into secondary vesicles and their respective adult derivatives

### Neural Crest Cells and Their Derivatives

During the invagination of the neural plate, a population of specialized cells located at the junction between the neural folds and the surface ectoderm detach and migrate. These are the [[Neural crest cells]], occasionally referred to as the 4th germ layer.

**Mnemonic to remember Neural Crest Derivatives:** 
* **P**lease **M**ake **A** **S**pecial **C**artilage **O**r **G**anglion!
*   **P**ia and arachnoid mater (leptomeninges)
*   **M**elanocytes (melanoblasts)
*   **A**drenal medulla
*   **S**chwann cells
*   **C**artilage of pharyngeal arches
*   **O**dontoblasts (dentine)
*   **G**anglia (Dorsal root ganglia, autonomic ganglia, and sensory ganglia of cranial nerves)

### Histogenesis of the Neural Tube

The wall of the neural tube initially consists of a single layer of pseudostratified columnar neuroepithelial cells. These cells multiply and differentiate to form three distinct zones:
1.  **Ventricular (Ependymal) Layer:** The innermost layer lining the central canal, which gives rise to ependymal cells.
2.  **Mantle (Intermediate) Layer:** The middle layer formed by migrating neuroblasts. It ultimately becomes the gray matter of the central nervous system.
3.  **Marginal Layer:** The outermost layer containing nerve fibers (axons) projecting from the neuroblasts. This layer becomes myelinated to form the white matter.

**Differentiation of the Mantle Layer**
As development progresses, the mantle layer is divided by a longitudinal groove called the *sulcus limitans* into two main functional regions:
*   **Alar Plate (Lamina):** The dorsal thickening, which is primarily involved in *sensory* (afferent) functions.
*   **Basal Plate (Lamina):** The ventral thickening, which is primarily involved in *motor* (efferent) functions.

### Positional Changes of the Spinal Cord

*   During the 3rd month of intrauterine life, the spinal cord extends the entire length of the embryo.
*   As development continues, the vertebral column and dura mater grow much faster longitudinally than the neural tube, causing the lower end of the spinal cord to shift relatively upward.
*   At birth, the spinal cord terminates at the level of the 3rd lumbar vertebra (L3).
*   In the adult, the spinal cord usually ends at the lower border of the 1st lumbar vertebra (L1) or the upper border of L2. The elongated nerve roots descending below this level form the *cauda equina*.

### Molecular Regulation

The precise development of the nervous system is controlled by specific genes and signaling molecules:
*   **Ventralization:** Sonic hedgehog (SHH) is secreted by the notochord to induce the formation of the basal (motor) plate.
*   **Dorsalization:** Bone morphogenetic proteins (BMP4 and BMP7) from the non-neural ectoderm induce the formation of the alar (sensory) plate.
*   **Regional Specification:** The development of the hindbrain is regulated by *HOX* genes, whereas the forebrain and midbrain regions are governed by *LIM1* and *OTX2* genes.

### Clinical Anatomy: Congenital Anomalies

Failure of the neural tube to close appropriately leads to Neural Tube Defects (NTDs), a group of structural anomalies that can be largely prevented by maternal folic acid supplementation during the first trimester.
*   **Anencephaly:** Results from the failure of the anterior neuropore to close, leading to an absent cranial vault and exposed, degenerated brain tissue.
*   **Spina Bifida:** Results from the failure of the posterior neuropore to close or the defective formation of the vertebral arches encompassing the spinal cord.
*   **Craniorachischisis:** The most severe form of an NTD, characterized by the failure of the entire neural tube to close.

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
