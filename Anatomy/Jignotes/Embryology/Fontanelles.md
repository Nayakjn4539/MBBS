---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 201
---

# Fontanelles

### Definition and Overview
Fontanelles are temporary, unossified membranous gaps located at the angles of the parietal bones in the neonatal skull. They serve as vital structural adaptations during embryological and early postnatal life, bridging the spaces where the bony sutures of the skull have not yet fully fused. 

There are a total of **six fontanelles** present in the newborn skull.

> [!warning] Diagram Alert
> superior and lateral views of the neonatal skull showing the six fontanelles

### Anatomical Classification and Locations

The six fontanelles are distributed across specific anatomical landmarks, which eventually ossify to form distinct suture junctions in the adult skull. 

| Fontanelle Name | Quantity | Anatomical Location (Adult Landmark) | Associated Sutures / Bones |
| :--- | :---: | :--- | :--- |
| **Anterior fontanelle** | 1 | Bregma | Junction of sagittal, coronal, and frontal (metopic) sutures. |
| **Posterior fontanelle** | 1 | Lambda | Junction of sagittal and lambdoid sutures. |
| **Anterolateral fontanelle** (or **Sphenoidal fontanelle**) | 2 | Pterion | Junction of frontal, parietal, temporal, and greater wing of sphenoid bone. |
| **Posterolateral fontanelle** (or **Mastoid fontanelle**) | 2 | Asterion | Junction of parietal, occipital, and mastoid part of the temporal bone. |

### Embryological and Physiological Functions

The fontanelles serve two primary, highly critical functions during the perinatal and postnatal periods:
1. **Facilitation of Childbirth (Molding)**: During vaginal delivery, the presence of these membranous gaps permits the cranial bones to override one another. This compressibility drastically decreases the size of the fetal head, allowing it to pass safely through the maternal birth canal.
2. **Accommodation of Brain Growth**: Postnatally, the fontanelles allow the underlying brain to rapidly expand and increase in volume during the first few years of life without being restricted by a rigid bony vault. 

### Ossification Timeline
All of these membranous gaps undergo progressive intramembranous ossification and generally become solid bone by **18 months** of postnatal age.

### Clinical Anatomy and Pathological Significance 

The fontanelles (particularly the anterior fontanelle) act as a "clinical window" into the infant's physiological and neurological status. 

* **Depressed fontanelle**: A sunken or depressed anterior fontanelle is a primary clinical indicator of decreased intracranial pressure, which is most commonly caused by severe dehydration.
* **Bulging fontanelle**: A bulging and tense anterior fontanelle indicates raised intracranial pressure. This can be seen in pathological conditions such as [[hydrocephalus]] (where there is abnormal accumulation of [[cerebrospinal fluid]] in the ventricular system) or acute intracranial infections like meningitis. 
* **Early Fusion (Craniosynostosis)**: If the fontanelles and sutures fuse prematurely, normal brain growth is severely restricted and stunted. This can lead to craniofacial deformities and, if uncorrected, children may suffer from reduced intelligence or developmental delays.
* **Pulsations**: The normal pulse wave of the underlying cerebral arteries can be palpated and sometimes visually observed through the anterior fontanelle.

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
