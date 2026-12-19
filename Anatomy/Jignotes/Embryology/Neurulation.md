---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 168
---

# Neurulation

### Definition and Overview
**Neurulation** is the fundamental embryological process during the third and fourth weeks of intrauterine life where the precursor **neural plate** folds and fuses to form the **[[neural tube]]**. This structure ultimately gives rise to the entire **[[central nervous system]]**, comprising the **brain** and the **[[spinal cord]]**. 

### Timeline and Phases of Neurulation

The process of **neurulation** progresses strictly through a craniocaudal sequence and can be broken down into specific developmental stages.

#### 1. Formation of the Neural Plate (16th–19th day)
*   **Induction:** The **[[notochord]]** and underlying mesenchyme secrete signals that induce the overlying **ectoderm** to thicken.
*   **Neurectoderm:** This thickened, specialized area of ectoderm is termed the **neurectoderm**.
*   **Structure:** It forms a slipper-shaped **neural plate** situated on the dorsal aspect of the embryonic disc, extending from the primitive knot caudally to the prochordal plate rostrally.

#### 2. Formation of Neural Groove and Neural Folds (20th–21st day)
*   **Invagination:** As the embryo grows, the center of the **neural plate** depresses downward to form a longitudinal **neural groove**.
*   **Elevation:** The lateral margins of the plate simultaneously elevate to form the **neural folds**.
*   **Neural Crest Segregation:** Cells located at the junction between the neural folds and the surface ectoderm differentiate into **[[neural crest cells]]**, which will later migrate to form components of the **[[peripheral nervous system]]** and other specialized tissues.

#### 3. Formation and Closure of the Neural Tube (22nd–28th day)
*   **Fusion:** The raised **neural folds** grow toward each other and begin to fuse in the midline. This fusion starts centrally (in the future cervical region) and zips up both cranially and caudally.
*   **Detachment:** As the tube fuses, it completely detaches from the overlying surface **ectoderm**. 

> [!warning] Diagram Alert
> stages of neurulation from neural plate to neural tube formation

### The Neuropores and their Closure
As the middle of the tube fuses, the cranial and caudal ends temporarily remain open to the **amniotic cavity**. These openings are known as **neuropores**.

| Neuropore | Closure Day | Somite Stage | Adult Remnant | Failure to Close Results In |
| :--- | :--- | :--- | :--- | :--- |
| **Anterior neuropore** | 25th day | 20-somite stage | **Lamina terminalis** | **[[Anencephaly]]** |
| **Posterior neuropore** | 28th day | 25-somite stage | **Terminal ventricle** | **Spina bifida** |

> **Mnemonic for Neuropore Closure:**
> *“**A**lways **P**unctual at **25** and **28**”*
> **A**nterior neuropore closes at day **25**.
> **P**osterior neuropore closes at day **28**.

> [!warning] Diagram Alert
> embryological closure of anterior and posterior neuropores

### Subdivisions of the Neural Tube
Once closed, the **neural tube** rapidly undergoes morphological changes to form the primary regions of the **central nervous system**.

1.  **Enlarged Cranial Part (Brain Vesicles):**
    *   **[[Prosencephalon]]** (Forebrain): Gives rise to the cerebrum, thalamus, and hypothalamus.
    *   **[[Mesencephalon]]** (Midbrain): Forms the midbrain structures.
    *   **[[Rhombencephalon]]** (Hindbrain): Forms the pons, medulla oblongata, and cerebellum.
2.  **Tubular Caudal Part:** 
    *   Remains relatively narrow and elongates to form the **spinal cord**.

### Histogenesis of the Neural Tube
The wall of the completely closed **neural tube** consists of a pseudostratified neuroepithelium. It divides into three distinct zones from the central lumen to the periphery:
1.  **Ependymal zone** (Matrix layer): Lines the central canal and ventricles; gives rise to neuroblasts and neuroglia.
2.  **Mantle zone**: Formed by migrating neuroblasts; develops into the **gray matter** of the CNS.
3.  **Marginal zone**: Contains the axonal processes of the developing neurons; becomes myelinated to form the **white matter** of the CNS.

### Clinical Anatomy: Neural Tube Defects (NTDs)
Abnormalities in **neurulation** lead to severe congenital malformations known as **[[neural tube defects]]**, highly associated with maternal folate (folic acid) deficiency during the first trimester. 

*   **Anencephaly**: Failure of the **anterior neuropore** to close. Results in the absence of the cranial vault and a degenerated, exposed brain mass. It is incompatible with life. Polyhydramnios is frequently associated.
*   **Spina Bifida**: Failure of the **posterior neuropore** to close or failure of the overlying vertebral arches to fuse. 
    *   *Spina bifida occulta:* Closed defect; spinal cord is normal, usually marked by a tuft of hair on the overlying skin.
    *   *Meningocele:* Protrusion of the meninges (pia and arachnoid) through the bony defect.
    *   *Meningomyelocele:* Protrusion of both the meninges and the **spinal cord** into the sac.
*   **Craniorachischisis**: The most severe form of NTD where the entire **neural tube** fails to close, leaving the brain and spinal cord entirely exposed.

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
