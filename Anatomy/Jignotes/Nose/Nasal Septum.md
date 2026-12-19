---
status: pending
tags: []
subject: Anatomy
topic: Nose
up: 1176
---
# Nasal Septum

The nasal septum is a median osseocartilaginous partition that divides the nasal cavity into right and left halves. It is covered by a mucous membrane and serves as the medial wall for both nasal cavities. The septum is rarely strictly median; its central part is often deflected to one side due to the overgrowth of its constituent parts.

#### Structural Components
The nasal septum consists of three main parts: bony, cartilaginous, and cuticular.

*   **Bony Part:** Formed almost entirely by the [[Vomer]] and the perpendicular plate of the [[Ethmoid bone]]. The margins also receive minor bony contributions from the nasal spine of the frontal bone, the rostrum of the sphenoid, and the nasal crests of the nasal, palatine, and maxillary bones.
*   **Cartilaginous Part:** Formed by the quadrilateral septal cartilage and the septal processes of the inferior nasal cartilages. 
*   **Cuticular Part (Lower End):** Formed by fibrofatty tissue that is covered by skin. The lowermost free margin of the septum is known as the columella.

> [!warning] Diagram Alert
> Sagittal section of the nasal septum showing the arrangement of the vomer, perpendicular plate of the ethmoid, and the septal cartilage
![Bones forming septum](https://teachmeanatomy.info/wp-content/uploads/Anatomy-of-the-Nasal-Septum-Bones-and-Cartilage.jpg)
#### Borders and Surfaces
The nasal septum possesses:
*   **Four borders:** Superior, inferior, anterior, and posterior.
*   **Two surfaces:** Right and left.

#### Blood Supply
The arterial supply to the nasal septum is remarkably rich to assist in conditioning inspired air. 

| Region of Nasal Septum | Arterial Supply |
| :--- | :--- |
| **Anterosuperior part** | Anterior and posterior ethmoidal arteries |
| **Anteroinferior part** | Septal branch of the superior labial artery (branch of facial artery) |
| **Posterosuperior part** | Sphenopalatine artery (This is the *main artery* of the nasal septum) |

**Little's Area and Kiesselbach's plexus**
Located in the anteroinferior part of the nasal septum, **Little's area** is highly vascular. It is the site of **Kiesselbach's plexus**, an extensive arterial anastomosis formed by four arteries:
1.  Septal branch of the superior labial artery
2.  Terminal part of the sphenopalatine artery
3.  Anterior ethmoidal artery
4.  Greater palatine artery
*(Note: The posterior ethmoidal artery does **not** take part in Kiesselbach's plexus).*

> **Mnemonic for Kiesselbach's Plexus Arteries:**
> **"S-S-A-G"** makes the nose bleed!
> **S**phenopalatine artery
> **S**uperior labial artery (septal branch)
> **A**nterior ethmoidal artery
> **G**reater palatine artery

#### Nerve Supply
The nerve supply of the septum mirrors its arterial supply and is divided into general sensory (from the trigeminal nerve) and special sensory components.

*   **General Sensory Nerves:**
    *   *Anterosuperior part:* Supplied by the internal nasal branches of the anterior ethmoidal nerve.
    *   *Posteroinferior part:* Supplied by the nasopalatine branch of the pterygopalatine ganglion (the main sensory nerve of the septum).
*   **Special Sensory Nerves:**
    *   *Olfactory area:* Olfactory nerves are strictly confined to the uppermost part of the septum (just below the cribriform plate) to mediate the sense of smell.

> [!warning] Diagram Alert
> Lateral view of the nasal septum illustrating the arterial anastomoses (Kiesselbach's plexus) and the distribution of the nasopalatine and anterior ethmoidal nerves

#### Lymphatic Drainage
*   **Anterior half:** Drains into the submandibular lymph nodes.
*   **Posterior half:** Drains into the retropharyngeal and upper deep cervical lymph nodes.

#### Clinical Anatomy
*   **Epistaxis (Nosebleed):** Little's area is the most common site of bleeding from the nose (epistaxis). Because it is situated in the anteroinferior part of the septum, it is highly susceptible to digital trauma (nose-picking) or drying out.
*   **Deviated Nasal Septum (DNS):** A pathological deviation of the nasal septum is frequently responsible for repeated attacks of the common cold, allergic rhinitis, and sinusitis. Severe deviations may obstruct the nasal airway and usually require surgical correction.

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
