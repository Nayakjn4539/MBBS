---
status: pending
tags: []
subject: Anatomy
topic: Neuroanatomy
up: 959
---
# General Somatic Efferent Nuclei

### General Somatic Efferent (GSE) Nuclei

The General Somatic Efferent (GSE) column is a group of motor nuclei located in the brainstem and spinal cord that supply skeletal muscles of somatic (myotomal) origin. Developmentally derived from the basal lamina of the neural tube, these nuclei represent the cranial continuation of the anterior gray column cells of the spinal cord. The GSE cranial nerve nuclei exclusively innervate the [[extraocular muscles]] (derived from pre-occipital somites) and the muscles of the tongue (derived from occipital somites). 

#### Key Cranial Nerve Nuclei in the GSE Column

**1. Oculomotor nucleus (Cranial Nerve III)**
*   **Location:** Situated in the midbrain at the level of the superior colliculus.
*   **Muscles Supplied:** The efferent fibers exit via the oculomotor nerve to supply 4.5 of the extrinsic muscles of the eyeball. These include the superior rectus, inferior rectus, medial rectus, inferior oblique, and the levator palpebrae superioris.
*   **Clinical Significance:** A lesion in this nucleus or its nerve results in an eye that is deviated "down and out", ptosis, and an inability to accommodate or constrict the pupil (if the nearby Edinger-Westphal nucleus is also involved).

**2. [[Trochlear nucleus]] (Cranial Nerve IV)**
*   **Location:** Located in the midbrain at the level of the inferior colliculus. 
*   **Muscles Supplied:** Its fibers supply skeletal muscles derived from pre-occipital somites, specifically innervating only the superior oblique muscle.
*   **Special Features:** It is the only cranial nerve to exit the brainstem dorsally and decussate (cross over) completely before innervating its target muscle. 

**3. [[Abducent nucleus]] (Cranial Nerve VI)**
*   **Location:** Positioned in the lower pons. It lies deep to the facial colliculus in the floor of the fourth ventricle.
*   **Muscles Supplied:** Provides somatic motor innervation exclusively to the lateral rectus muscle of the eye.
*   **Clinical Significance:** Damage to the abducent nucleus or nerve causes a failure of abduction of the affected eye, resulting in a medial squint and diplopia.

**4. [[Hypoglossal nucleus]] (Cranial Nerve XII)**
*   **Location:** Found in the medulla oblongata, lying paramedially in the floor of the fourth ventricle deep to the hypoglossal triangle.
*   **Muscles Supplied:** Innervates muscles derived from the occipital somites. This includes all intrinsic and extrinsic muscles of the tongue, with the singular exception of the palatoglossus muscle (which is supplied by the vagus nerve).

#### GSE in the Spinal Cord
The GSE column extends continuously throughout the entire spinal cord to provide motor innervation to the skeletal muscles of the trunk and limbs. A specialized cranial extension of this spinal GSE column is the nucleus of the phrenic nerve, which supplies the diaphragm.

### Summary of GSE Cranial Nerve Nuclei

| Cranial Nerve | Nucleus | Brainstem Location | Muscles Innervated | Embryological Origin |
| :--- | :--- | :--- | :--- | :--- |
| **CN III** | Oculomotor | Midbrain (Superior Colliculus) | Superior, Inferior & Medial Recti; Inferior Oblique; Levator Palpebrae Superioris | Pre-occipital somites |
| **CN IV** | Trochlear | Midbrain (Inferior Colliculus) | Superior Oblique | Pre-occipital somites |
| **CN VI** | Abducent | Lower Pons | Lateral Rectus | Pre-occipital somites |
| **CN XII** | Hypoglossal | Medulla Oblongata | Intrinsic & Extrinsic Tongue Muscles (Except Palatoglossus) | Occipital somites |

> [!warning] Diagram Alert
> transverse section of the brainstem showing the dorsal to ventral arrangement of functional nuclear columns with the general somatic efferent column positioned most medially adjacent to the midline

### Mnemonic for GSE Cranial Nerves and Extraocular Muscle Innervation

To remember which Cranial Nerves make up the GSE column, remember that they are all the factors/multiples forming the number 12: 
**3, 4, 6, and 12**

To remember the specific GSE innervation of the extraocular muscles:
**LR6 - SO4 - Rest 3**
*   **LR6:** **L**ateral **R**ectus is innervated by CN **6** (Abducent)
*   **SO4:** **S**uperior **O**blique is innervated by CN **4** (Trochlear)
*   **Rest 3:** All the **Rest** of the extraocular muscles are innervated by CN **3** (Oculomotor)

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
