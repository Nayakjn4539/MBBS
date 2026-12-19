---
status: pending
tags: []
subject: Anatomy
topic: Skull
up: 1039
---
# Wormian Bones

### Wormian Bones (Sutural Bones)

**Definition and Origin**
Wormian bones, synonymously known as sutural bones, are small, irregular islands of bone occasionally found within the sutures and fontanelles of the human skull. They derive their eponym from Ole Worm (1588–1654), a Danish physician and Professor of Medicine at the University of Copenhagen. 

**Formation and Etiology**
These accessory bones are formed by additional or separate ossification centers. Their initial formation is hypothesized to be a result of dural strain and increased sutural width during cranial development. Generally, they are considered to be of genetic rather than pathological etiology. 

> [!warning] Diagram Alert
> lateral and posterior view of the skull highlighting the lambdoid suture, asterion, and pterion to show common locations of wormian bones

### Anatomical Locations
Wormian bones can appear in various cranial sutures, but their frequency varies significantly depending on the anatomical landmark.

| Frequency | Anatomical Site | Special Name / Notes |
| :--- | :--- | :--- |
| **Most Common** | Lambdoid suture and Lambda | Frequently found interspersed along the tortuous path of this suture. |
| **Most Common** | Asterion | Found at the junction of the parietal, temporal, and occipital bones. |
| **Common** | Pterion | Known specifically as an *epipteric bone*. |
| **Occasional** | Sagittal and Coronal sutures | Can be observed scattered within these major vault sutures. |
| **Rare** | Bregma | Known specifically as *OS Kerckring*. |

*Note: A large, central bone located at the apex of the squamous occipital is sometimes referred to as the Inca bone (interparietal bone), which represents a membranous part of the occipital bone that failed to fuse with the rest of the bone.*

### Clinical Significance
While isolated sutural bones appear to have no clinical significance and are considered normal genetic variants, their presence in high numbers or specific patterns serves as an important clinical marker for various congenital and developmental anomalies. 

Wormian bones are classically associated with the following conditions:
*   **Hydrocephalus:** Sutural bones are highly common in hydrocephalic skulls, likely due to the increased intracranial pressure causing separation of the cranial bones and allowing secondary ossification centers to form.
*   **[[Osteogenesis imperfecta]]:** A genetic connective tissue disorder characterized by brittle bones.
*   **Cleidocranial dysostosis:** A congenital condition characterized by defective ossification of the clavicles and cranial vault. 

### Mnemonic for Clinical Associations
To remember the three major pathological conditions associated with a high prevalence of Wormian bones, remember that the skull says **"OUCH"**:
*   **O** - **O**steogenesis imperfecta
*   **U** - (Un-fused clavicles) **C**leidocranial dysostosis
*   **H** - **H**ydrocephalus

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
