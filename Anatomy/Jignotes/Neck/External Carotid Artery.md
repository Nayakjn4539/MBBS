---
status: pending
tags: []
subject: Anatomy
topic: Neck
up: 1131
---
# External Carotid Artery

### Origin and Extent
The **External Carotid Artery** is one of the two terminal branches of the Common carotid artery. 
*   **Level of Bifurcation:** It begins in the neck at the level of the upper border of the thyroid cartilage (approximately at the C3-C4 vertebral level).
*   **Termination:** It ends behind the neck of the mandible within the substance of the [[Parotid gland]] by dividing into its two terminal branches.

### Course and Location
*   **Trajectory:** The artery has a slightly curved course. It is convex forwards in its lower half and concave forwards in its upper half.
*   **Relative Position:** Initially, in its lower part, it lies *anteromedial* to the internal carotid artery. As it ascends, it becomes *anterolateral* to the internal carotid artery.

### Relations
**In the [[Carotid triangle]] (Lower Part):**
The artery is comparatively superficial here.
*   **Superficial (Anterior) Relations:**
    *   Covered by the anterior border of the sternocleidomastoid muscle.
    *   Crossed superficially by the cervical branch of the facial nerve and the [[Hypoglossal nerve]].
    *   Crossed by the facial, lingual, and superior thyroid veins.
*   **Deep (Posterior) Relations:**
    *   The wall of the pharynx.
    *   The superior laryngeal nerve (which divides into the external and internal laryngeal nerves deep to the artery).

**Above the Carotid Triangle (Upper Part):**
*   Passes deep to the posterior belly of the digastric muscle and the stylohyoid muscle.
*   Enters the substance of the Parotid gland where it lies deep to the facial nerve and the retromandibular vein.

> [!warning] Diagram Alert
> anatomical course and relations of the external carotid artery in the neck

### Branches
The external carotid artery gives off eight main branches in the neck and head region. 

| Branch Name | Direction/Type | Key Distribution/Notes |
| :--- | :--- | :--- |
| **Superior thyroid artery** | Anterior | Supplies the thyroid gland and larynx; its origin is related to the external laryngeal nerve. |
| **Lingual artery** | Anterior | Runs tortuously deep to the hyoglossus muscle to supply the tongue. |
| **Facial artery** | Anterior | Highly tortuous; supplies the face, palatine tonsil, and submandibular gland. |
| **Ascending pharyngeal artery** | Medial | Smallest branch; supplies the pharynx and meninges. |
| **Occipital artery** | Posterior | Ascends to the back of the scalp; accompanied by the hypoglossal nerve crossing it. |
| **Posterior auricular artery** | Posterior | Supplies the scalp behind the ear and the auricle. |
| **[[Maxillary artery]]** | Terminal | Larger terminal branch; supplies deep structures of the face, upper/lower teeth, and meninges. |
| **Superficial temporal artery** | Terminal | Smaller terminal branch; palpable in front of the ear; supplies the temporal region. |

> [!warning] Diagram Alert
> branches of the external carotid artery

**Mnemonic to remember the branches:**
*“**S**ome **A**natomists **L**ike **F**reaking **O**ut **P**oor **M**edical **S**tudents”*
*   **S**uperior thyroid
*   **A**scending pharyngeal
*   **L**ingual
*   **F**acial
*   **O**ccipital
*   **P**osterior auricular
*   **M**axillary
*   **S**uperficial temporal

### Surface Marking
The external carotid artery can be marked on the surface of the neck by joining two specific points:
1.  **Point 1:** On the anterior border of the sternocleidomastoid muscle at the level of the upper border of the thyroid cartilage.
2.  **Point 2:** On the posterior border of the neck of the mandible.
*Drawing the line:* Join these points with a broad line that is slightly *convex forwards* in its lower half and *concave forwards* in its upper half.

### Clinical Anatomy (Applied Aspects)
*   **Ligation and Retraction:** While excising the submandibular salivary gland, the external carotid artery (or its facial branch) must be properly secured before division. If not, it may retract through the stylomandibular ligament and cause serious, life-threatening bleeding.
*   **Palpation (Anaesthetist’s Arteries):** The terminal *superficial temporal artery* can be easily palpated as it crosses the root of the zygoma just in front of the tragus of the ear. The *facial artery* is palpable at the anteroinferior angle of the masseter muscle on the base of the mandible.
*   **Epistaxis:** The sphenopalatine artery (a terminal branch of the maxillary artery) forms Kiesselbach’s plexus at Little’s area on the nasal septum. It is known as the "artery of epistaxis" because it is the most common source of nasal bleeding.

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
