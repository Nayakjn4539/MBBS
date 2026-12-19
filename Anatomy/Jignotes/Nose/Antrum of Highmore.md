---
status: pending
tags: []
subject: Anatomy
topic: Nose
up: 1181
---
# Antrum of Highmore

### Antrum of Highmore (Maxillary Sinus)

The **Antrum of Highmore** is the eponymous name for the Maxillary Sinus, which is the largest of the paranasal air sinuses. It is a pyramid-shaped, air-filled cavity situated within the body of the maxilla. Like all paranasal sinuses, its primary functions include making the skull lighter, humidifying and warming inspired air, and adding resonance to the voice.

#### Boundaries and Relations
The Maxillary Sinus is uniquely shaped and closely related to several important facial and cranial structures:

| Boundary | Anatomical Structure | Important Relations |
| :--- | :--- | :--- |
| **Roof** | Inferior orbital margin / Floor of the orbit | The infraorbital nerve courses through the roof (infraorbital canal). |
| **Floor** | Alveolar process of the maxilla | Closely related to the roots of the upper premolar and molar teeth. |
| **Base (Medial Wall)** | Lateral wall of the nasal cavity | Contains the opening (ostium) into the nasal cavity. |
| **Apex** | Zygomatic process of the maxilla | Extends laterally toward the zygomatic bone. |

*Mnemonic to remember the boundaries:* **R**oofs **O**rbit, **F**loors **A**lveolus, **B**ase **N**ose, **A**pex **Z**ygoma.

#### Drainage Pathway
*   The sinus communicates with the nasal cavity via the maxillary sinus ostium.
*   It opens specifically into the posterior part of the *hiatus semilunaris*, which is located in the middle meatus of the lateral wall of the nose. 
*   An accessory maxillary ostium is present in about 5% of normal individuals and up to 25% of patients with chronic rhinosinusitis.

> [!warning] Diagram Alert
> Coronal section of the facial skeleton demonstrating the pyramidal shape of the maxillary sinus, its boundaries including the orbital floor and alveolar process, and its drainage pathway through the hiatus semilunaris into the middle meatus

#### Clinical Anatomy

**1. Maxillary Sinusitis**
*   The maxillary sinus is the most commonly infected paranasal sinus.
*   **Drainage Difficulty:** Gravity-dependent drainage is highly inefficient because the natural ostium lies at a much higher level than the floor of the sinus. This anatomical setup predisposes individuals to chronic sinusitis.
*   **Referred Pain:** Pain originating from maxillary sinusitis is frequently referred to the upper teeth.

**2. Dental Connections and Complications**
*   **Spread of Infection:** Due to the proximity of the sinus floor to the oral cavity, infections can easily spread from a caries (decayed) tooth directly into the sinus.
*   **Oronasal Fistulae:** The roots of the upper molars project very close to or into the sinus cavity. Extraction of these teeth can inadvertently tear the thin bony floor, resulting in the formation of an oronasal fistula (an abnormal connection between the oral cavity and the maxillary sinus).

**3. Surgical Drainage (Antrum Puncture)**
*   Because of its poor natural drainage, a severely infected or blocked sinus often requires surgical intervention.
*   The sinus can be drained artificially by breaking the thin bony wall under the inferior concha to enter via the inferior meatus, or by surgically enlarging the natural ostium in the middle meatus.

**4. Maxillary Sinus Tumors**
*   Carcinoma of the maxillary sinus can progressively invade its surrounding bony boundaries. 
*   Invasion upwards into the orbit can displace the eyeball; downward invasion affects the oral cavity/palate; medial invasion enters the nasal cavity; and anterior invasion protrudes onto the face.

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
