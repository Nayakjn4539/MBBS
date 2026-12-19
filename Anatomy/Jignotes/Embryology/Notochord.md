---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 167
---

# Notochord

### Definition and Overview
The notochord is a solid, midline rod of cells that forms the central axis of the developing embryo. It acts as the primary skeletal support of the early embryo and serves as a vital secondary organizer, inducing the overlying ectoderm to form the neural plate and [[neural tube]]. 

### Formation of the Notochord
The development of the notochord occurs during the third week of embryonic development (gastrulation) and progresses through several distinct sequential stages:

> [!warning] Diagram Alert
> stages of notochord formation illustrating the primitive knot blastopore notochordal process notochordal canal and definitive notochord

1. **Formation of the Primitive Knot:**
   The cranial end of the [[primitive streak]] becomes thickened. This thickened part is called the primitive knot (also known as the primitive node or Hensen's node).
2. **Formation of the Notochordal Process:**
   A depression appears in the center of the primitive knot known as the blastopore (or primitive pit). Cells from the knot multiply and migrate cranially in the midline, between the ectoderm and endoderm, reaching up to the caudal margin of the prochordal plate. This solid cord of migrating cells forms the notochordal process (or head process).
3. **Formation of the Notochordal Canal:**
   The cavity of the blastopore extends inward into the solid notochordal process, hollowing it out to convert it into a tube called the notochordal canal.
4. **Intercalation and Breakdown:**
   The cells forming the floor of the notochordal canal intercalate (mix) with the underlying endoderm. The floor then gradually breaks down, creating a temporary communication between the amniotic cavity (via the blastopore) and the [[yolk sac]] known as the neurenteric canal.
5. **Formation of the Notochordal Plate:**
   Following the breakdown of the floor, the remaining roof of the canal flattens out to form a flat plate of cells called the notochordal plate.
6. **Formation of the Definitive Notochord:**
   The process of flattening is soon reversed. The notochordal plate curves inward to assume a tubular shape again, followed by active cellular proliferation that converts it into a solid rod. This solid rod completely detaches from the endoderm to become the definitive notochord.

### Roles and Functions of the Notochord
* **Axis Determination:** The notochord establishes the craniocaudal axis (longitudinal axis) as well as the right and left sides of the embryo.
* **Neural Induction:** It acts as an embryonic organizer by inducing the overlying ectoderm to thicken into the neural plate, which subsequently folds to form the neural tube (a process called neurulation).
* **Sclerotome Induction:** It induces the surrounding [[paraxial mesoderm]] (specifically the sclerotome) to migrate medially and surround the notochord, ultimately differentiating into the vertebral column and base of the skull. 

### Fate of the Notochord
While the notochord is a prominent structure forming the entire central axis in the embryonic stage, it mostly regresses and disappears as the vertebral bodies develop around it. However, specific functional remnants persist into adult life.

**Mnemonic for Notochord Remnants: N-A-T**
* **N**ucleus pulposus
* **A**pical ligament of dens
* **T**ectorial membrane

| Embryonic Structure | Adult Derivative / Fate |
| :--- | :--- |
| **Major portion of Notochord** | Disappears completely (replaced by bone of the vertebral bodies) |
| **Intervertebral segments** | Expands to form the nucleus pulposus within the intervertebral discs |
| **Cranial continuation** | Forms the apical ligament of dens (attached to the axis vertebra) |
| **Associated cervical region** | Contributes to the tectorial membrane |

### Clinical Anatomy
* **Chordoma:** A rare, slow-growing congenital malignant tumor arising from the persistent cellular remnants of the notochord. Because the notochord extends from the head to the tailbone in the embryo, a chordoma can appear anywhere along the spine but is most frequently seen at the extreme ends: the cranial end (base of the skull) or the caudal end (sacrococcygeal region).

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
