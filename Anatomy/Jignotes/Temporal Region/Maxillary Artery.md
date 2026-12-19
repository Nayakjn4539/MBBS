---
status: pending
tags: []
subject: Anatomy
topic: Temporal Region
up: 1142
---
# Maxillary Artery

The maxillary artery is the larger terminal branch of the [[External carotid artery]]. It begins behind the neck of the mandible under cover of the parotid gland and has a wide territory of distribution, supplying both deep and superficial structures of the facial, temporal, and infratemporal regions.

> [!warning] Diagram Alert
> course and branches of the three parts of the maxillary artery in the infratemporal and pterygopalatine regions

#### Course and Divisions
The maxillary artery runs forwards deep to the neck of the mandible, below the auriculotemporal nerve, and enters the infratemporal fossa. It is anatomically divided into **three parts** based on its relation to the Lateral pterygoid muscle.

| Part | Name | Course & Relations |
| :--- | :--- | :--- |
| **First Part** | **Mandibular Part** | Runs horizontally forwards between the neck of the mandible and the sphenomandibular ligament, below the auriculotemporal nerve, and along the lower border of the lateral pterygoid. Its branches require bony foramina to pass through. |
| **Second Part** | **Pterygoid Part** | Runs upwards and forwards, typically superficial to the lower head of the lateral pterygoid muscle. |
| **Third Part** | **Pterygopalatine Part** | Passes between the two heads of the lateral pterygoid muscle and passes through the pterygomaxillary fissure to enter the [[Pterygopalatine fossa]]. Its branches require bony foramina to pass through. |

#### Branches of the Maxillary Artery

**1. Branches of the First (Mandibular) Part**
These branches supply structures within the cranial cavity, the ear, and the lower jaw. 
*   **Deep auricular artery:** Supplies the skin of the external acoustic meatus and the outer surface of the tympanic membrane.
*   **Anterior tympanic artery:** Passes through the petrotympanic fissure to supply the inner surface of the tympanic membrane.
*   **Middle meningeal artery:** Enters the cranial cavity through the *foramen spinosum* to supply the cranial bones, bone marrow (diploe), trigeminal and facial nerves, and the dura mater.
*   **Accessory meningeal artery:** Enters through the *foramen ovale*; its main distribution is extracranial to the pterygoid muscles.
*   **Inferior alveolar artery:** Enters the *mandibular foramen* to supply the lower teeth, gums, and the mylohyoid muscle.

**2. Branches of the Second (Pterygoid) Part**
These are primarily muscular branches supplying the muscles of mastication.
*   **Masseteric artery:** Supplies the masseter muscle.
*   **Deep temporal arteries (Anterior & Posterior):** Supply the temporalis muscle.
*   **Pterygoid branches:** Supply the medial and lateral pterygoid muscles.
*   **Buccal artery:** Supplies the skin and mucosa of the cheek.

**3. Branches of the Third (Pterygopalatine) Part**
These branches emerge within the pterygopalatine fossa and supply the upper jaw, midface, and nasal cavities.
*   **Posterior superior alveolar artery:** Passes through alveolar canals in the maxilla to supply upper molar and premolar teeth, gums, and the maxillary sinus.
*   **Infraorbital artery:** Passes through the inferior orbital fissure to supply lower orbital muscles, the lacrimal sac, maxillary sinus, and upper incisor/canine teeth.
*   **Greater palatine artery:** Passes through the greater palatine canal to supply the soft palate, palatine tonsil, palatine glands, and upper gums.
*   **Pharyngeal artery:** Passes through the palatovaginal (pharyngeal) canal to supply the roof of the nose, pharynx, auditory tube, and sphenoidal sinus.
*   **Artery of the pterygoid canal:** Supplies the auditory tube, upper pharynx, and middle ear.
*   **Sphenopalatine artery (Terminal Branch):** Passes through the sphenopalatine foramen to supply the lateral and medial walls of the nasal cavity and paranasal sinuses. 

#### Territory of Distribution
The maxillary artery provides extensive vascular supply to:
*   External and middle ears, and the auditory tube.
*   The dura mater of the cranial cavity.
*   The upper and lower jaws, including all teeth.
*   The muscles of the temporal and infratemporal regions (muscles of mastication).
*   The nose and paranasal air sinuses.
*   The palate and the root of the pharynx.

#### Clinical Anatomy
*   **Extradural Hemorrhage:** The anterior branch of the Middle meningeal artery passes deep to the pterion (a thin area of the lateral skull). In head injuries, a fracture here can tear the artery, leading to an acute *extradural (epidural) hemorrhage*. This forms a compressing hematoma over the brain's motor area, manifesting as contralateral hemiplegia. It represents a surgical emergency requiring trephination (burr holes).
*   **Epistaxis (Nosebleeds):** The Sphenopalatine artery is clinically known as the *"artery of epistaxis"*. It forms a vital part of *Kiesselbach’s plexus* in Little’s area at the anteroinferior angle of the nasal septum, which is the most common site for nasal bleeding.
*   **Dental Hemorrhage:** Bleeding from the lower teeth involves branches of the inferior alveolar artery (1st part). Bleeding from the upper teeth involves the posterior superior alveolar and infraorbital arteries (3rd part). 

> **Mnemonics for Maxillary Artery Branches**
> *Overall Branches:* **DAM I AM Piss Drunk But Stupid Drunk** (Deep auricular, Anterior tympanic, Middle meningeal, Inferior alveolar, Accessory meningeal | Pterygoid, Deep temporal, Buccal | Sphenopalatine, Descending/greater palatine...)
> 
> *Third Part Branches specifically:* **PIGPAS**
> **P**osterior superior alveolar, **I**nfraorbital, **G**reater palatine, **P**haryngeal, **A**rtery to pterygoid canal, **S**phenopalatine.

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
