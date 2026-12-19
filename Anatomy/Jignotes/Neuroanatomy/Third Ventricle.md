---
status: pending
tags: []
subject: Anatomy
topic: Neuroanatomy
up: 986
---
# Third Ventricle

### Features of the Third Ventricle
The third ventricle is a midline, slit-like cavity derived from the primitive forebrain vesicle. It represents the central cavity of the [[Diencephalon]].

*   **Shape & Position:** It is a narrow, vertical cleft situated in the median plane, sandwiched between the two thalami (laterally) and extending downwards into the [[Hypothalamus]].
*   **Interthalamic Adhesion:** The lateral walls are frequently joined across the midline by a band of grey matter called the interthalamic adhesion (massa intermedia).
*   **Choroid Plexus:** The roof contains the vascular tela choroidea, which suspends the choroid plexus of the third ventricle responsible for secreting cerebrospinal fluid (CSF).
*   **CSF Flow:** It receives CSF from the lateral ventricles and drains it into the fourth ventricle.

> [!warning] Diagram Alert
> sagittal section of the brain showing the boundaries and recesses of the third ventricle

---

### Boundaries of the Third Ventricle

The boundaries of the third ventricle are formed by various structures of the forebrain and midbrain. 

| Boundary | Structures Forming the Boundary |
| :--- | :--- |
| **Anterior Wall** | Formed predominantly by the Lamina terminalis, anterior commissure, and the anterior columns of the fornix. |
| **Posterior Wall** | Formed by the pineal gland/body, the posterior commissure, and the opening into the cerebral aqueduct. |
| **Roof** | Formed by a layer of ependyma covered by the vascular tela choroidea of the third ventricle. |
| **Floor** | Formed by hypothalamic structures and midbrain tegmentum (slopes downwards and forwards). |
| **Lateral Wall** | Upper part: Medial surface of the anterior two-thirds of the thalamus. <br> Lower part: Medial aspect of the hypothalamus. <br> *(These two parts are separated by the hypothalamic sulcus).* |

#### Mnemonic for the Floor of the Third Ventricle
To remember the structures forming the floor of the third ventricle from **Anterior to Posterior**: 
***O**nly **T**all **I**ntelligent **M**edical **P**rofessionals*
*   **O**ptic chiasma
*   **T**uber cinereum
*   **I**nfundibulum (pituitary stalk)
*   **M**ammillary bodies
*   **P**osterior perforated substance (and tegmentum of midbrain)

---

### Recesses of the Third Ventricle
The cavity of the third ventricle extends into the surrounding structures as pouch-like projections known as recesses.

1.  **Optic Recess:** Situated at the anteroinferior angle, located just above the optic chiasma.
2.  **Infundibular Recess:** A funnel-shaped downward extension of the cavity into the infundibulum (stalk) of the pituitary gland.
3.  **Pineal Recess:** A backward projection extending into the stalk of the pineal body (between the superior and inferior laminae of the pineal stalk).
4.  **Suprapineal Recess:** A blind diverticulum extending posteriorly above the pineal body and below the tela choroidea.
5.  **Anterior (Vulvar) Recess:** A small, triangular angular projection located anteriorly between the anterior commissure and the diverging anterior columns of the fornix. 

---

### Openings and Communications

The third ventricle serves as a central transit hub for CSF circulation and communicates with other ventricular cavities via three distinct openings:

*   **Anterosuperiorly (Paired Openings):** 
    Communicates with the right and left lateral ventricles through the right and left **Interventricular foramen (of Monro)**. These foramina are located between the anterior column of the fornix and the anterior tubercle of the thalamus.
*   **Posteroinferiorly (Single Opening):** 
    Communicates with the fourth ventricle through the **Cerebral aqueduct (of Sylvius)**. This narrow canal traverses the midbrain, connecting the posterior part of the third ventricle to the upper angle of the fourth ventricle.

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
