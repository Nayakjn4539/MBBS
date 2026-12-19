---
status: pending
tags: []
subject: Anatomy
topic: Skull
up: 1037
---
# Cranial Points

### Cranial Points (Craniometric Landmarks)

Cranial points are standardized, specific anatomical landmarks on the skull used extensively in physical anthropology, forensic medicine, neurosurgery, and radiological imaging to ensure precise measurements and structural orientation. 

> [!warning] Diagram Alert
> Lateral and superior views of the skull highlighting the locations of major craniometric points like pterion, asterion, bregma, lambda, inion, and nasion

#### Major Cranial Points

**1. Pterion**
*   **Location:** An H-shaped sutural junction on the lateral aspect of the skull (temporal fossa).
*   **Bones Involved (4):** Frontal, Parietal, Squamous part of Temporal, and Greater wing of Sphenoid.
*   **Development:** Corresponds to the site of the anterolateral (sphenoidal) fontanelle in neonates.
*   **Clinical Significance:** It is the thinnest part of the lateral skull wall. The anterior division of the middle meningeal artery runs completely deep to it. A fracture at the pterion can rupture this vessel, leading to a life-threatening extradural hemorrhage (epidural hematoma).

**2. Asterion**
*   **Location:** A star-shaped point on the posterolateral aspect of the skull.
*   **Sutures Involved (3):** Junction of the lambdoid, parietomastoid, and occipitomastoid sutures.
*   **Development:** Corresponds to the site of the posterolateral (mastoid) fontanelle in neonates.
*   **Clinical Significance:** Serves as a surgical landmark for the transverse-sigmoid venous sinus complex in lateral approaches to the posterior cranial fossa.

**3. Bregma**
*   **Location:** The point on the superior vault (calvaria) of the skull where the coronal suture and sagittal suture intersect.
*   **Development:** Corresponds to the site of the anterior fontanelle in infants, which typically closes by 18 to 24 months of age. 
*   **Clinical Significance:** Used to assess hydration status and intracranial pressure in infants (bulging indicates raised intracranial pressure; sunken indicates dehydration).

**4. Lambda**
*   **Location:** The point on the posterior aspect of the skull where the sagittal suture meets the lambdoid suture.
*   **Development:** Corresponds to the site of the posterior fontanelle in neonates, which normally closes by 2 to 3 months of age.

**5. Inion**
*   **Location:** The most prominent projecting point on the external occipital protuberance at the back of the skull. 
*   **Clinical Significance:** Marks the attachment site for the ligamentum nuchae and trapezius muscle, and serves as a landmark for the confluence of dural venous sinuses internally.

**6. Nasion**
*   **Location:** The central depression at the root of the nose where the frontal bone intersects with the two nasal bones (frontonasal suture).

**7. Glabella**
*   **Location:** The smooth, slightly depressed median elevation on the frontal bone, located just superior to the nasion and between the superciliary arches (eyebrows).

**8. Obelion**
*   **Location:** A point on the sagittal suture intersected by an imaginary line drawn between the two parietal foramina.

**9. Jugal Point**
*   **Location:** The angle between the temporal border of the zygomatic bone and the upper border of the zygomatic arch.

---

### Summary Table of Cranial Points

| **Cranial Point** | **Anatomical Location / Intersection** | **Clinical / Developmental Significance** |
| :--- | :--- | :--- |
| **Pterion** | Frontal, Parietal, Temporal (squamous), Sphenoid (greater wing) | Overlies middle meningeal artery; site of anterolateral fontanelle |
| **Asterion** | Lambdoid, parietomastoid, occipitomastoid sutures | Overlies transverse-sigmoid sinus complex; site of posterolateral fontanelle |
| **Bregma** | Coronal and sagittal sutures | Site of anterior fontanelle (closes 18-24 months) |
| **Lambda** | Sagittal and lambdoid sutures | Site of posterior fontanelle (closes 2-3 months) |
| **Inion** | Most prominent point of external occipital protuberance | Attachment for ligamentum nuchae; marks confluence of sinuses |
| **Nasion** | Frontonasal suture (root of the nose) | Standard radiological and craniometric reference point |
| **Glabella** | Between superciliary arches on the frontal bone | Anthropological measurement point |

---

### Memory Aids & Mnemonics

*   **Bones meeting at the Pterion:** **F**ast **P**aced **T**ime **S**pace (**F**rontal, **P**arietal, **T**emporal, **S**phenoid).
*   **Fontanelles to Cranial Points mapping:**
    *   *Anterior* fontanelle $\rightarrow$ **A**nterior = **B**regma (A-B)
    *   *Posterior* fontanelle $\rightarrow$ **P**osterior = **L**ambda (P-L)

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
