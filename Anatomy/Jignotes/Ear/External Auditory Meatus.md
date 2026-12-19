---
status: pending
tags: []
subject: Anatomy
topic: Ear
up: 1185
---
# External Auditory Meatus

### General Features and Dimensions
The external auditory meatus (EAM), or external auditory canal, is a tubular passage that conducts sound waves from the concha of the auricle to the [[tympanic membrane]]. 
*   **Total Length:** It measures approximately 2.5 cm when measured from the floor of the concha, and about 4 cm when measured from the tragus. 
*   **Diameter & Shape:** The canal is oval in cross-section. Its greatest diameter is obliquely inclined posteroinferiorly at the external orifice, but it becomes nearly horizontal at its medial end. 

> [!warning] Diagram Alert
> S-shaped course of the external auditory meatus and its divisions into cartilaginous and bony parts

### Course and Curvature
The external acoustic meatus does not follow a straight anatomical course. It forms an **S-shaped curve** that can be divided into three distinct parts based on its direction,:
1.  **Pars Externa (Outer part):** Directed medially, forwards, and upwards.
2.  **Pars Media (Middle part):** Directed medially, backwards, and upwards.
3.  **Pars Interna (Inner part):** Directed medially, forwards, and downwards.

*Mnemonic for Otoscopic Examination in Adults:* To straighten this S-shaped curve and properly visualize the tympanic membrane, pull the pinna **"Up, Back, and Out"** (upwards, backwards, and slightly laterally). 

### Anatomical Subdivisions
The external auditory meatus is divided into two structurally distinct parts: an outer cartilaginous part and an inner osseous (bony) part.

| Feature | Cartilaginous Part | Osseous (Bony) Part |
| :--- | :--- | :--- |
| **Proportion** | Lateral one-third. | Medial two-thirds. |
| **Length** | Approximately 8 mm. | Approximately 16 mm. |
| **Structural Framework** | Continuous with the auricular cartilage; deficient posterosuperiorly (the gap is filled by fibrous collagen tissue). | Formed mainly by the tympanic plate of the temporal bone (C-shaped); roof and posterosuperior wall formed by the squamous part of the temporal bone. |
| **Special Features** | Contains the **Fissures of Santorini** (2 or 3 deep fissures in its anterior wall). | Contains the **Isthmus**, which is the narrowest constriction of the canal, located about 2 cm deep from the concha. |
| **Medial End** | Attached to the bony meatus by fibrous tissue. | Closed by the obliquely set tympanic membrane, making the floor and anterior wall longer than the roof and posterior wall. |

### Lining and Histology
*   The entire meatus is lined by thin skin that is firmly adherent to the underlying perichondrium and periosteum. 
*   The skin of the cartilaginous part contains hair follicles, sebaceous glands, and ceruminous glands.
*   Ceruminous glands are modified apocrine sweat glands that secrete cerumen (earwax) to protect the canal.

### Anatomical Relations
The bony and cartilaginous walls of the EAM share critical relationships with several cranial and facial structures:
*   **Anteriorly:** The condylar process of the mandible is situated anteriorly, partially separated from the cartilaginous meatus by a small portion of the [[parotid gland]]. 
*   **Posteriorly:** The mastoid air cells are separated from the meatus by only a very thin layer of bone. 
*   **Superiorly:** The deepest part of the meatus is situated below the epitympanic recess and anteroinferior to the mastoid antrum.

### Neurovascular Supply

**Arterial Supply:**
Blood supply to the meatus is derived from three main sources:
*   Posterior auricular artery.
*   Deep auricular branch of the maxillary artery.
*   Auricular branches of the superficial temporal artery.

**Venous Drainage:**
Venous blood drains into the external jugular vein, the maxillary vein, and the pterygoid venous plexus.

**Lymphatic Drainage:**
The lymphatics drain into the preauricular, postauricular, and superficial cervical lymph nodes associated with the auricle.

**Nerve Supply:**
Sensory innervation of the external auditory meatus is highly specific and clinically significant:
| Segment of Meatus | Sensory Nerve | Root Value/Origin |
| :--- | :--- | :--- |
| **Anterior half** | auriculotemporal nerve | Branch of the Mandibular nerve (V3). |
| **Posterior half** | Auricular branch of the [[vagus nerve]] (Arnold's nerve) | Branch of the Vagus nerve (CN X). |

### Embryological Development
*   The external acoustic meatus is developmentally derived from the **first ectodermal cleft**.
*   A solid core of ectodermal cells (meatal plug) proliferates towards the middle ear and later canalizes to form the complete patent meatus. 
*   *Congenital Anomalies:* Failure of this canalization process results in atresia (absence or closure) of the external auditory canal, a condition often associated with microtia.

### Clinical Anatomy (Applied Anatomy)
*   **Otoscopic Examination:** Due to the S-shaped curvature, the auricle must be pulled *upwards, backwards, and slightly laterally* in adults to view the tympanic membrane. In infants, the bony canal is not yet developed, and the meatus is predominantly cartilaginous; therefore, the auricle must be pulled *downwards and backwards*.
*   **Furuncles (Boils):** Infections or boils in the external auditory meatus are excruciatingly painful because the skin is tightly and firmly adherent to the underlying periosteum and perichondrium, leaving no room for swelling.
*   **Fissures of Santorini:** These natural defects in the anterior cartilaginous wall provide a potential pathway for tumours or superficial infections (like otitis externa) to escape the confines of the canal and spread deeply into the adjacent parotid gland and skull base.
*   **Vagal Reflexes ("Ear Cough"):** Irritation of the auricular branch of the vagus nerve in the posterior wall (e.g., by earwax impaction or clinical syringing) can reflexly provoke a persistent cough, nausea, vomiting, or even reflex cardiac inhibition (bradycardia). 
*   **Impacted Cerumen:** Excessive accumulation of earwax can lead to profound itching and conductive deafness, which is commonly relieved by syringing the ear with warm water.
*   **Trauma:** Because of the anterior relation to the temporomandibular joint, a severe blow to the chin can drive the mandibular condyle backwards, fracturing the anterior wall of the bony meatus.

#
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
