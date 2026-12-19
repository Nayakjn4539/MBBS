---
status: pending
tags: []
subject: Anatomy
topic: Nose
up: 1177
---

# Lateral Wall of Nose

### Bony Skeleton of the Lateral Wall
The lateral wall of the nasal cavity is irregular and complex, formed by the articulated contributions of several bones. It separates the nasal cavity from the orbit above, the maxillary sinus below, and the lacrimal sac anteriorly.

| Direction | Contributing Bones |
| :--- | :--- |
| **Anteriorly** | Nasal bone, Frontal process of maxilla, Lacrimal bone |
| **Middle** | Labyrinth of ethmoid (bearing superior and middle conchae), Inferior nasal concha (an independent bone) |
| **Posteriorly** | Perpendicular plate of palatine bone, Medial pterygoid plate of sphenoid bone |

### Subdivisions of the Lateral Wall
The lateral wall is morphologically and functionally divided into three main areas from anterior to posterior:
1. **Vestibule:** A small depressed area in the anterior part. It is lined by modified skin containing short, stiff, curved hairs called *vibrissae*, which trap large particulate matter.
2. **Atrium of the Middle Meatus:** A shallow depression lying above the vestibule and anterior to the middle meatus. 
3. **Posterior Region (Conchae and Meatuses):** The highly irregular posterior part containing three shelf-like bony projections called **conchae** (turbinates) and the corresponding groove-like spaces situated below each concha called **meatuses**.

### Conchae and Meatuses
The conchae increase the surface area of the nasal cavity for effective air-conditioning (warming and humidifying) of inspired air. The spaces below them receive openings from various [[paranasal sinuses]] and ducts. 

| Meatus / Recess | Location | Openings Received |
| :--- | :--- | :--- |
| **Sphenoethmoidal Recess** | Triangular fossa just above and posterior to the superior concha | Sphenoidal air sinus |
| **Superior Meatus** | Shallowest meatus, immediately below the superior concha | Posterior ethmoidal air cells |
| **Middle Meatus** | Wide space below the middle concha | **1. Frontal sinus** (via infundibulum/frontonasal duct)<br>**2. Anterior ethmoidal air cells**<br>**3. Middle ethmoidal air cells** (opens on the *ethmoidal bulla*)<br>**4. Maxillary sinus** (opens into the posterior part of the *hiatus semilunaris*) |
| **Inferior Meatus** | Largest meatus, below the inferior concha | nasolacrimal duct (guarded by a mucosal fold known as *Hasner's valve* or *plica lacrimalis*) |

* **Key Anatomical Features of the Middle Meatus:**
  * *Ethmoidal Bulla:* A rounded bony elevation produced by the underlying middle ethmoidal air cells.
  * *Hiatus Semilunaris:* A deep, crescent-shaped sulcus lying just below the ethmoidal bulla.
  * *Infundibulum:* A short, funnel-shaped passage at the anterior end of the hiatus semilunaris.

### Arterial Supply
The lateral wall has a rich, highly anastomosing blood supply dividing roughly into four quadrants:
* **Antero-superior quadrant:** Supplied by the anterior ethmoidal artery and posterior ethmoidal artery (branches of the ophthalmic artery).
* **Antero-inferior quadrant:** Supplied by the alar and lateral nasal branches of the facial artery.
* **Postero-superior quadrant:** Supplied by the lateral nasal branches of the sphenopalatine artery (the major artery of the nasal cavity).
* **Postero-inferior quadrant:** Supplied by branches of the greater palatine artery.

### Venous Drainage
The venous channels generally follow the arteries and form a rich plexus:
* **Anteriorly:** Drains into the facial vein.
* **Posteriorly:** Drains into the pharyngeal and pterygoid venous plexuses.
* **Superiorly:** Drains into the superior ophthalmic vein (which connects to the cavernous sinus, representing a potential route for the spread of infection).

### Nerve Supply
The innervation is divided into special sensory (for smell) and general sensory (for pain, touch, and temperature):
1. **Special Sensory:** The [[olfactory nerve]] (CN I) supplies the specialized olfactory epithelium in the uppermost part of the lateral wall, extending down to the superior concha. 
2. **General Sensory:** 
   * *Antero-superior quadrant:* Anterior ethmoidal nerve (branch of Ophthalmic nerve, V1).
   * *Antero-inferior quadrant:* Anterior superior alveolar nerve (branch of Maxillary nerve, V2).
   * *Postero-superior quadrant:* Posterior superior lateral nasal branches from the [[pterygopalatine ganglion]] (V2).
   * *Postero-inferior quadrant:* Posterior inferior lateral nasal branches from the greater palatine nerve (V2).

### Lymphatic Drainage
* **Anterior half:** Drains into the submandibular lymph nodes.
* **Posterior half:** Drains into the retropharyngeal and upper deep cervical lymph nodes.

### Clinical Anatomy
* **Maxillary Sinusitis:** The natural ostium of the maxillary sinus opens into the hiatus semilunaris of the middle meatus. Because this opening is situated at a higher level than the floor of the sinus, gravity drainage is poor, making it highly susceptible to chronic infection and fluid accumulation.
* **Epistaxis:** The lateral wall and septum contain rich vascular anastomoses. Bleeding from the nose is commonly linked to the sphenopalatine artery (often called the "artery of epistaxis").
* **Concha Bullosa:** Occasionally, the middle concha is pneumatized (contains an air cell) and enlarged. A massively enlarged concha bullosa can mechanically obstruct the middle meatus and compromise sinus drainage.

***

**Mnemonic for Openings in the Middle Meatus:**
**"FAME"**
* **F**rontal sinus
* **A**nterior ethmoidal air cells
* **M**axillary sinus
* **M**iddle ethmoidal air cells (E is for Ethmoidal!)

> [!warning] Diagram Alert
> lateral wall of nasal cavity showing conchae, meatuses, and openings of paranasal sinuses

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
