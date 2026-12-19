---
status: pending
tags: []
subject: Anatomy
topic: Head And Face
up: 1087
---
# Palpebral Fissure

The Palpebral Fissure is the naturally occurring elliptical space or opening situated between the upper and lower eyelids (palpebrae). It acts as the anatomical window to the anterior surface of the eye, exposing the underlying ocular structures to the external environment. 

### Boundaries and Margins
The superior and inferior eyelids meet at the extremities of the palpebral fissure to form specific angles.
*   **Lateral Canthus (Outer Angle):** The sharper, more acute junction of the eyelids on the temporal side.
*   **Medial Canthus (Inner Angle):** The more rounded junction of the eyelids on the nasal side. 
*   **Free Margins:** The edges of both the upper and lower eyelids contain eyelashes (cilia) that project outward to protect the fissure from debris.

### Structures Visible Through the Palpebral Fissure
When the eyes are open, the palpebral fissure exposes several key structures of the eyeball:
1.  **[[Sclera]]**: The opaque, tough white outer coat of the eyeball.
2.  **[[Cornea]]**: The transparent, circular anterior structure covering the iris and pupil.
3.  **Iris**: The highly vascular, coloured part of the eye, visible directly through the transparent cornea.
4.  **Pupil**: The dark, circular aperture in the centre of the iris that regulates light entry.

### Structures at the Medial Canthus
The medial aspect of the palpebral fissure is modified to accommodate the lacrimal (tear) drainage apparatus:
*   **Lacus Lacrimalis:** A small, triangular, lake-like space located at the inner canthus.
*   **Lacrimal Caruncle:** A small, reddish, fleshy elevation located within the lacus lacrimalis, consisting of modified skin and sebaceous glands.
*   **Plica Semilunaris:** A vertical, crescent-shaped fold of the bulbar conjunctiva located just lateral to the lacrimal caruncle.

> [!warning] Diagram Alert
> Anterior view of the eye showing the palpebral fissure, medial and lateral canthi, sclera, cornea, and lacrimal caruncle

### Muscular Control of the Palpebral Fissure
The size of the palpebral fissure is dynamically controlled by antagonistic muscles that open and close the eyelids.

| Action | Muscle | Nerve Supply | Function |
| :--- | :--- | :--- | :--- |
| **Opening** | **[[Levator palpebrae superioris]]** | Oculomotor nerve (CN III) & Sympathetic fibers | Elevates the upper eyelid, widening the palpebral fissure. |
| **Closing** | **Orbicularis oculi** | Facial nerve (CN VII) | Acts as the sphincter of the eyelids. The palpebral part closes the fissure gently (blinking/sleeping), while the orbital part closes it forcefully. |

**Mnemonic to remember muscle actions:** 
* **L**evator **L**ifts (Opens the fissure)
* **O**rbicularis **O**ccludes (Closes the fissure)

### Clinical Anatomy
*   **Ptosis:** A condition characterized by the drooping of the upper eyelid, which abnormally narrows the palpebral fissure. This can be caused by a lesion of the oculomotor nerve paralyzing the levator palpebrae superioris, or by a loss of sympathetic innervation (Horner's syndrome) paralyzing the superior tarsal (Müller's) muscle.
*   **Bell's Palsy (Facial Nerve Paralysis):** Damage to the facial nerve causes paralysis of the orbicularis oculi muscle. The patient presents with an inability to close the palpebral fissure on the affected side, leading to a loss of the blink reflex, dry eye, and overflow of tears onto the cheek (epiphora).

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
