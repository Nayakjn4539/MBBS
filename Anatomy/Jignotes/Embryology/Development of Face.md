---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 212
---

# Development of Face

During the 4th week of intrauterine development, the face begins to form around the stomatodeum (the primitive mouth). The stomatodeum is bounded cranially by the bulging of the developing brain and caudally by the [[pericardium]]. The formation of facial structures is driven by the proliferation of underlying mesoderm, guided by the migration of [[neural crest cells]] into the head and neck region.

> [!warning] Diagram Alert
> schematic representation showing the five facial primordia around the stomatodeum during the 4th week of development

#### The Five Facial Primordia
The face develops primarily from five eminences or processes that surround the stomatodeum:
1.  **Unpaired frontonasal process**: Formed by the proliferation of mesoderm covering the ventral aspect of the developing forebrain.
2.  **Paired maxillary processes**: These arise as dorsal branches from the first pharyngeal arch (also known as the mandibular arch).
3.  **Paired mandibular processes**: These form the ventral portion of the first pharyngeal arch.

#### Formation of Nasal Placodes and Pits
*   Bilateral localized ectodermal thickenings called nasal placodes (or olfactory placodes) appear on the ventrolateral aspects of the frontonasal process, induced by the underlying forebrain.
*   The margins of these placodes rapidly proliferate and become raised, causing the center to sink below the surface, forming nasal pits.
*   The raised margins of the nasal pits form the medial nasal process on the inner side and the lateral nasal process on the outer side.
*   Simultaneously, lens placodes appear lateral and cranial to the nasal placodes.

#### Morphogenesis of Facial Structures
The progressive growth and fusion of these processes shape the definitive features of the face:

*   **Lower Lip and Lower Jaw**: The right and left mandibular processes grow towards each other and fuse in the midline. This fusion establishes the lower margin of the stomatodeum and gives rise to the lower lip and lower jaw.
*   **Upper Lip**: The formation of the upper lip is complex. Each maxillary process grows medially, fusing first with the adjacent lateral nasal process and subsequently with the medial nasal process. The two medial nasal processes also fuse together in the midline. The median part of the upper lip (the philtrum) derives its mesoderm from the frontonasal process, but the ectoderm of the maxillary processes overgrows this median area. Consequently, the skin of the entire upper lip is supplied by the [[maxillary nerve]].
*   **Cheeks**: The cheeks are formed by the fusion of the posterior parts of the maxillary processes and the mandibular processes.
*   **Nose**: 
    *   The frontonasal process gives rise to the forehead, the dorsum of the nose, and the [[nasal septum]]. 
    *   The fused medial nasal processes form the bridge, crest, and tip of the nose. 
    *   The lateral nasal processes form the alae (wings) of the nose.
*   **Nasolacrimal Duct**: The line of fusion between the maxillary process and the lateral nasal process creates a groove called the nasooptic furrow (or nasolacrimal sulcus). A strip of ectoderm gets buried along this furrow, which later canalizes to form the nasolacrimal duct.

#### Derivatives of Facial Primordia

| Facial Process | Anatomical Derivatives | Sensory Innervation |
| :--- | :--- | :--- |
| **Frontonasal process** | Forehead, external nose (dorsum), [[nasal cavity]], nasal septum, philtrum | Ophthalmic nerve (except the skin of the philtrum, which is innervated by the maxillary nerve) |
| **Maxillary process** | Cheeks, upper lip (except the mesoderm of the philtrum), upper jaw, secondary palate | Maxillary nerve |
| **Mandibular process** | Lower lip, lower jaw, chin | Mandibular nerve |

*Mnemonic to remember the sensory innervation of the face based on embryology:*
**O**nly **M**y **M**other -> **O**phthalmic (Forehead/Nose), **M**axillary (Upper jaw/Cheeks), **M**andibular (Lower jaw/Chin).

#### Timeline of Facial Development
*   **4th week (28th day)**: The frontonasal process, maxillary processes, and mandibular processes are identifiable. Lens placodes and nasal placodes emerge.
*   **5th week (31-35 days)**: The nasal pits are established.
*   **7th week**: Eyelids form; the maxillary process fuses with the medial nasal process.

> [!warning] Diagram Alert
> flowchart detailing the progression of face development from the 4th week to the 7th week including the fusion anomalies

#### Developmental Anomalies of the Face
Defective fusion of the facial processes leads to various congenital anomalies:
*   **Harelip / Cleft lip**: Caused by the failure of fusion between the maxillary process and the medial nasal process. It can be unilateral or bilateral.
*   **Oblique facial cleft**: Results from the non-fusion of the maxillary process with the lateral nasal process along the line of the nasolacrimal sulcus.
*   **Macrostomia**: An abnormally large mouth resulting from the incomplete fusion of the maxillary processes and mandibular processes.
*   **Microstomia**: An abnormally small mouth resulting from excessive fusion of the maxillary processes and mandibular processes.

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
