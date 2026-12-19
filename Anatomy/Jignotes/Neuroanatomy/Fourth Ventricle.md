---
status: pending
tags: []
subject: Anatomy
topic: Neuroanatomy
up: 985
---
# Fourth Ventricle

### Location and General Features
The **fourth ventricle** is a tent-shaped, fluid-filled cavity of the hindbrain. 
*   **Position:** It is situated dorsal (posterior) to the [[Pons]] and the upper part of the [[Medulla oblongata]], and ventral (anterior) to the [[Cerebellum]].
*   **Lining:** The cavity is completely lined by *ependyma* and contains cerebrospinal fluid (CSF).
*   **Continuity:** It is continuous superiorly with the cerebral aqueduct (of Sylvius) of the midbrain and inferiorly with the central canal of the spinal cord.

> [!warning] Diagram Alert
> Sagittal section and posterior view of the brainstem showing the boundaries, floor, and recesses of the fourth ventricle

### Lateral Boundaries
The lateral boundaries of the fourth ventricle are formed by the cerebellar peduncles and associated dorsal column tubercles.
*   **Superolateral boundary:** Formed by the superior cerebellar peduncles.
*   **Inferolateral boundary:** Formed by the gracile tubercles, cuneate tubercles, and the inferior cerebellar peduncles.

### The Roof (Posterior Wall)
The roof is tent-shaped and projects backward towards the cerebellum. It is composed of:
*   **Cranial part (upper part):** Formed by the *superior medullary velum*, which bridges the angular interval between the two superior cerebellar peduncles.
*   **Caudal part (lower part):** Formed by the *inferior medullary velum* and a thin sheet of non-nervous tissue comprising ependyma and a vascular layer of pia mater (tela choroidea). 

### The Floor (Rhomboid Fossa)
The floor of the fourth ventricle is diamond or rhomboid in shape and is commonly referred to as the **rhomboid fossa**. It is formed by the posterior surfaces of the pons and the upper (open) part of the medulla oblongata.

| Topographical Part | Anatomical Formation | Key Structural Features |
| :--- | :--- | :--- |
| **Upper triangular part** | Formed by the dorsal surface of the pons. | Features the *facial colliculus* (elevation produced by the internal genu of the facial nerve around the abducent nucleus). |
| **Lower triangular part** | Formed by the dorsal surface of the open medulla oblongata. | Features the *hypoglossal triangle* (medially) and the *vagal triangle* (laterally). |
| **Intermediate part** | Junctional area marked by transversely running nerve fibers. | Features the *striae medullares* and the laterally situated *vestibular area*. |

*   **General landmarks of the floor:** 
    *   *Median sulcus:* Divides the floor into symmetrical right and left halves.
    *   *Sulcus limitans:* A longitudinal groove lateral to the median elevation.
    *   *Medial eminence:* An elevation between the median sulcus and sulcus limitans.

### Angles
The diamond-shaped cavity possesses four distinct angles:
1.  **Superior angle:** Continuous with the cerebral aqueduct of the midbrain.
2.  **Inferior angle:** Continuous with the central canal of the spinal cord.
3.  **Lateral angles (two):** One on each side, extending laterally towards the inferior cerebellar peduncles to form the lateral recesses.

### Recesses of the Fourth Ventricle
The main cavity of the fourth ventricle has five extensions or recesses to accommodate the CSF:
*   **Two lateral recesses:** Pass laterally in the interval between the inferior cerebellar peduncle (ventrally) and the peduncle of the flocculus (dorsally).
*   **One median dorsal recess:** Extends posteriorly into the white core of the cerebellum.
*   **Two lateral dorsal recesses:** Located on each side of the median dorsal recess, projecting superiorly above the inferior medullary velum.

### Openings (Apertures)
The cerebrospinal fluid produced by the choroid plexus inside the ventricular system escapes into the Subarachnoid space through three distinct openings located in the caudal part of the roof of the fourth ventricle:
*   **Median aperture (Foramen of Magendie):** A single, large opening situated caudally, serving as the principal communication between the ventricular system and the subarachnoid space.
*   **Lateral apertures (Foramina of Luschka):** Two openings situated at the extreme ends of the lateral recesses.

*Mnemonic to remember the openings:*
*   **M**agendie = **M**edian aperture (1)
*   **L**uschka = **L**ateral apertures (2)

### Clinical Anatomy
*   **Hydrocephalus:** Tumors in the posterior cranial fossa (infratentorial tumors) can easily compress or block the foramina of Luschka and Magendie, or the cerebral aqueduct. This prevents the escape of CSF into the subarachnoid space, leading to a marked early rise in intracranial pressure and subsequent hydrocephalus.
*   **Vital Center Involvement:** The floor of the fourth ventricle houses crucial autonomic regulatory centers (respiratory, cardiovascular, vasomotor). Rapid expansion of lesions or herniation of the brainstem can place pressure on these vital centers, causing severe cardiorespiratory compromise.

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
