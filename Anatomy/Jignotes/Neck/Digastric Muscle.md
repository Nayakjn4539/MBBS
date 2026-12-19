---
status: pending
tags: []
subject: Anatomy
topic: Neck
up: 1105
---
# Digastric Muscle

The digastric muscle is a prominent suprahyoid muscle of the neck, uniquely characterized by possessing two distinct muscular bellies united by an intermediate fibrous tendon. It forms a critical anatomical landmark for the triangles of the neck and belongs to the first muscular plane of the suprahyoid region.

#### Origin, Insertion, and Morphology

The muscle features an anterior and a posterior belly, which differ in their bony attachments and embryological origins.

| Part | Attachment Details |
| :--- | :--- |
| **Anterior Belly** | Arises from the digastric fossa on the lower border of the mandible, near the symphysis menti. |
| **Posterior Belly** | Arises from the mastoid notch of the temporal bone, located medial to the mastoid process. |
| **Intermediate Tendon** | The two bellies converge into an intermediate tendon, which is tethered to the body and greater cornu of the [[hyoid bone]] by a fascial sling. The tendon is characteristically enveloped by the split lower end of the stylohyoid muscle. |

#### Nerve Supply and Embryological Basis

Because the two bellies of the digastric originate from different pharyngeal arches during embryonic development, they possess a dual nerve supply.

*   **Anterior Belly:** Supplied by the nerve to mylohyoid, a branch of the inferior alveolar nerve (derived from the mandibular nerve). This corresponds to its development from the **1st pharyngeal arch**.
*   **Posterior Belly:** Supplied by the [[facial nerve]]. This corresponds to its development from the **2nd pharyngeal arch**.

#### Actions

*   When the mandible is fixed, it elevates the hyoid bone during the initial stages of deglutition (swallowing).
*   When the hyoid bone is fixed by infrahyoid muscles, it depresses the mandible to assist in opening the mouth.

#### Anatomical Relations

The digastric muscle is a key boundary-forming structure in the anterior region of the neck. 

*   **Digastric (Submandibular) Triangle Boundaries:** The anterior belly forms the anteroinferior boundary, while the posterior belly forms the posteroinferior boundary. The base is formed by the lower border of the mandible.
*   **Superficial Relations of Posterior Belly:** Platysma, sternocleidomastoid, retromandibular vein, and both the parotid and [[submandibular gland]].
*   **Deep/Medial Relations of Posterior Belly:** Hyoglossus muscle, internal jugular vein, hypoglossal nerve, internal and external carotid arteries, and the facial and lingual arteries.

#### Anatomical Variations

*   The anterior belly may occasionally cross the midline or fuse entirely with the underlying mylohyoid muscle.
*   The posterior belly may lack the intermediate tendon, attaching directly to the mandible, or it may be augmented by an accessory slip arising from the styloid process.

> [!warning] Diagram Alert
> Illustration showing the lateral view of the neck highlighting the anterior and posterior bellies of the digastric muscle forming the digastric triangle, with its intermediate tendon tethered to the hyoid bone

***

**Mnemonic to remember the dual nerve supply:**
**"A.M. P.M."**
*   **A**nterior belly = **M**andibular nerve (via nerve to mylohyoid)
*   **P**osterior belly = **M**otor branch of Facial nerve (to be exact, the facial nerve controls facial expressions, but here it supplies the posterior belly).
*Alternatively:* **A**nterior is **A**lveolar (Inferior); **P**osterior is **P**hacial (Facial). 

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
