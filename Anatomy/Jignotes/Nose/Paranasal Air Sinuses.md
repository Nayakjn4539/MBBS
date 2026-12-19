---
status: pending
tags: []
subject: Anatomy
topic: Nose
up: 1179
---
# Paranasal Air Sinuses

Paranasal air sinuses are air-filled spaces present within some bones around the nasal cavities. They are named according to the bones in which they are located: the frontal, maxillary, sphenoidal, and ethmoidal sinuses. 

#### General Features and Functions
*   **Epithelial Lining:** They are lined by respiratory mucosa, which is a thin ciliated pseudostratified columnar epithelium with numerous goblet cells. The sinus mucosa is thinner, less vascular, and contains fewer goblet cells compared to the nasal mucosa. 
*   **Mucociliary Clearance:** Cilia are evenly distributed near the apertures to clear mucus from the sinuses into the nasal cavity via the mucociliary escalator.
*   **Functions:** 
    *   Make the skull lighter.
    *   Warm up and humidify the inspired air.
    *   Add resonance to the voice.

#### Development
*   **Origin:** Ectodermal in origin. 
*   **Process:** They appear as diverticula (outpouchings) from the nasal cavity and gradually invade the adjacent bones. 
*   **Timeline:** They are rudimentary or absent at birth, enlarge rapidly between 6 to 7 years of age, and reach full size only after puberty. 

> [!warning] Diagram Alert
> coronal section of the skull showing the nasal cavity and the paranasal air sinuses draining into the meatuses

---

### Detailed Anatomy of Individual Sinuses

#### 1. Frontal Sinuses
*   **Location:** Situated within the frontal bone, deep to the superciliary arches. 
*   **Characteristics:** The right and left sinuses are usually unequal in size and are separated by a bony septum. They are better developed in males. 
*   **Drainage:** Opens into the Middle meatus of the nose at the anterior end of the hiatus semilunaris, either directly through the infundibulum or via the frontonasal duct. 
*   **Blood and Nerve Supply:** Supplied by the supraorbital artery and supraorbital nerve. Venous drainage is into the supraorbital and superior ophthalmic veins.

#### 2. Maxillary Sinuses (Antrum of Highmore)
*   **Location & Size:** The Maxillary sinus is the largest paranasal sinus, located within the body of the maxilla. 
*   **Shape & Boundaries:** It is pyramidal in shape. 
    *   *Base:* Formed by the lateral wall of the nose.
    *   *Apex:* Directed laterally into the zygomatic process of the maxilla.
    *   *Roof:* Formed by the floor of the orbit.
    *   *Floor:* Formed by the alveolar process of the maxilla and lies approximately 1.25 cm below the level of the floor of the nose. It is intimately related to the roots of the upper premolar and molar teeth.
*   **Drainage:** Opens into the middle meatus at the posterior part of the hiatus semilunaris. The ostium lies at a higher level than its floor, making natural gravitational drainage difficult. 
*   **Blood and Nerve Supply:** Anterior, middle, and posterior superior alveolar vessels and nerves.

#### 3. Sphenoidal Sinuses
*   **Location:** Lie within the body of the sphenoid bone. 
*   **Characteristics:** Usually asymmetrical and separated by an irregular intersphenoidal septum. 
*   **Drainage:** Opens into the Sphenoethmoidal recess of the nasal cavity.
*   **Important Relations:** 
    *   *Superiorly:* Optic chiasma and hypophysis cerebri (pituitary gland).
    *   *Laterally:* [[Cavernous sinus]] and the internal carotid artery.
*   **Blood and Nerve Supply:** Posterior ethmoidal vessels and nerves.

#### 4. Ethmoidal Sinuses
*   **Location:** Consist of thin-walled, interconnecting air spaces (ethmoidal cells) located within the labyrinth of the ethmoid bone. 
*   **Groups & Drainage:** 
    *   *Anterior group:* Opens into the middle meatus at the anterior part of the hiatus semilunaris.
    *   *Middle group:* Opens into the middle meatus directly on or above the ethmoidal bulla. 
    *   *Posterior group:* Opens into the superior meatus.
*   **Blood and Nerve Supply:** Anterior and posterior ethmoidal vessels and nerves.

---

### Summary of Sinus Drainage

| Paranasal Sinus | Site of Drainage in Nasal Cavity |
| :--- | :--- |
| **Frontal Sinus** | Middle meatus (anterior hiatus semilunaris) |
| **Maxillary Sinus** | Middle meatus (posterior hiatus semilunaris) |
| **Anterior Ethmoidal** | Middle meatus (hiatus semilunaris) |
| **Middle Ethmoidal** | Middle meatus (ethmoidal bulla) |
| **Posterior Ethmoidal** | Superior meatus |
| **Sphenoidal Sinus** | Sphenoethmoidal recess |

> **Mnemonic for Middle Meatus Drainage:**
> Remember **"FAME"** to recall the sinuses draining into the Middle Meatus:
> **F**rontal sinus
> **A**nterior ethmoidal cells
> **M**axillary sinus
> **E**thmoidal (Middle) cells.

---

### Clinical Anatomy

*   **Sinusitis:** Inflammation of the mucous membrane lining the sinuses. It causes headache, persistent thick purulent discharge, and an altered, less resonant voice. Diseased sinuses appear opaque on transillumination and radiography.
*   **Referred Pain Pathologies:**
    *   *Maxillary Sinusitis:* Pain is referred to the upper teeth and infraorbital skin because they share innervation from the maxillary nerve. 
    *   *Frontal Sinusitis:* Pain is localized to the forehead, typically exhibiting a diurnal pattern (peaks in the morning and subsides by afternoon). 
    *   *Ethmoidal Sinusitis:* Pain is referred to the medial side of the orbit and forehead (supplied by the ophthalmic division of the trigeminal nerve).
*   **Maxillary Sinus Drainage Issues:** Since the maxillary ostium sits higher than the floor of the sinus, gravity drainage is poor. Surgical drainage is achieved by *antrum puncture* through the inferior meatus, or via the *Caldwell-Luc operation* through the canine fossa.
*   **Oronasal Fistula:** Because the roots of the upper premolar and molar teeth project into the floor of the maxillary sinus, dental abscesses can erode into the sinus. Tooth extraction can occasionally tear the mucosal floor, creating an abnormal communication between the oral cavity and the sinus.
*   **Transsphenoidal Surgery:** The anatomical position of the sphenoidal sinus directly inferior to the pituitary gland allows neurosurgeons to safely access and remove pituitary tumors through the nasal cavity and sphenoidal sinus.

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
