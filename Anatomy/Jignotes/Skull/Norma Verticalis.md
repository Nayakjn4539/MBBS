---
status: pending
tags: []
subject: Anatomy
topic: Skull
up: 1031
---
# Norma Verticalis

> [!warning] Diagram Alert
> Superior view of the skull showing bones, sutures, and landmarks of norma verticalis

### Shape and Outline
*   When viewed from above, the skull is generally **oval** in shape.
*   It is characteristically wider posteriorly than anteriorly. 
*   In some individuals, the contour may appear more circular.

### Bones Forming the Vault
The superior aspect of the skull is composed of parts of four bones. 

| Bone | Quantity | Location |
| :--- | :---: | :--- |
| **[[Frontal bone]]** | 1 | Forms the anterior portion (upper part of the forehead) |
| **Parietal bones** | 2 | Situated on each side, forming the major bulk of the vault |
| **Occipital bone** | 1 | Forms the posterior and uppermost part |

### Sutures
Three major sutures are consistently visible when viewing the skull from above, with a fourth being occasionally present. 

1. **Coronal Suture:** Placed anteriorly and runs transversely. It articulates the frontal bone with the two parietal bones.
2. **Sagittal suture:** Placed centrally in the median plane. It articulates the right and left parietal bones with each other. 
3. **Lambdoid Suture:** Placed posteriorly. It articulates the two parietal bones with the squamous part of the occipital bone.
4. ***Metopic Suture* (Occasional):** If present, it lies strictly in the median plane of the frontal bone, representing a failure of fusion between the two fetal halves of the frontal bone. 

*Mnemonic for Sutures:* **C**ats **S**cratch **L**oudly (**C**oronal, **S**agittal, **L**ambdoid).

### Named Features and Landmarks
*   **Vertex:** The absolute highest point on the sagittal suture. 
*   **Bregma:** The exact meeting point of the coronal and sagittal sutures. 
*   **Lambda:** The exact meeting point of the sagittal and lambdoid sutures.
*   **Parietal Tuber (Eminence):** The point of maximum convexity on the outer surface of each parietal bone. This is the site where ossification of the parietal bone begins.
*   **Parietal Foramina:** Small openings usually located one on each side of the sagittal suture, approximately 2.5 to 3.75 cm in front of the lambdoid suture. They transmit an **emissary vein** connecting the superior sagittal sinus to the extracranial veins of the scalp.
*   **Obelion:** The specific point on the sagittal suture lying strictly between the two parietal foramina.
*   **Temporal Lines:** The superior and inferior temporal lines can be seen laterally. They begin at the zygomatic process of the frontal bone, arch backward and upward, and cross over the frontal and parietal bones.

### Clinical Anatomy
*   **Diagnostic use of Fontanelles:** At birth, the bregma and lambda are occupied by membranous gaps known as the anterior and posterior fontanelles, respectively. 
    *   *Dehydration:* A depressed anterior fontanelle is an excellent clinical indicator of severe fluid volume deficit (dehydration) in infants.
    *   *Intracranial Pressure:* A bulging anterior fontanelle indicates raised intracranial pressure (e.g., hydrocephalus, meningitis).
*   **Childbirth Mechanics:** The membranous fontanelles and un-fused sutures allow the bones of the cranial vault to override one another during parturition. This helps to temporarily decrease the size of the fetal head for smooth passage through the birth canal.
*   **Brain Growth:** If the fontanelles and sutures fuse prematurely (craniosynostosis), brain growth is mechanically stunted, which can lead to intellectual deficits.
*   **Caput Succedaneum:** This is a soft, spongy tissue swelling on the scalp (often over the parietal region of the *norma verticalis*) caused by the rupture of superficial capillaries due to mechanical pressure during vaginal delivery. It is completely benign and resolves spontaneously within a few days of postnatal life. 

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
