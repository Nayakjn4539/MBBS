---
status: pending
tags: []
subject: Anatomy
topic: Oral Cavity
up: 1162
---
# Eustachian Tube

### Eustachian Tube (Pharyngotympanic / Auditory Tube)

The Eustachian tube is a trumpet-shaped, osseocartilaginous channel that connects the [[middle ear]] cavity to the [[nasopharynx]]. It serves as a crucial anatomical crossroad between the upper respiratory tract and the auditory system.

#### Dimensions and Orientation
*   **Length:** Approximately 36 mm to 40 mm (4 cm) long in adults.
*   **Direction:** The tube is directed **downwards, forwards, and medially**.
*   **Angulation:** It forms an angle of 45° with the sagittal plane and 30° with the horizontal plane.

#### Anatomical Parts
The tube is structurally divided into two continuous parts:
1.  **Bony Part:** Located in the posterior, lateral portion closest to the middle ear (within the petrous temporal bone).
2.  **Cartilaginous Part:** Located in the anterior, medial portion closest to the nasopharynx.

#### Functions
*   **Pressure Equalization:** Maintains equal air pressure on both aspects (inner and outer) of the tympanic membrane to ensure optimal hearing.
*   **Protection:** Protects the middle ear from the normal acoustic and fluid environment of the nasopharynx, including loud sounds.
*   **Clearance:** Facilitates mucociliary clearance and fluid "drainage" from the middle ear down into the nasopharynx.

#### Mechanism of Opening
The tube is usually **closed** at rest to protect the middle ear. 
*   It actively opens during physiological actions such as **swallowing, yawning, and sneezing**.
*   **Muscular Control:** The opening mechanism is primarily controlled by the contraction of the tensor veli palatini and **levator veli palatini** muscles.

**Mnemonic:** 
To remember the muscles that open the tube and equalize pressure: 
*You must **Tense** and **Elevate** to pop your ears!* 
(**Tens**or veli palatini and **Levat**or veli palatini)

#### Embryological Development
*   The Eustachian tube develops from the endodermal **tubotympanic recess**. 
*   This recess is derived from the dorsal part of the **1st** and part of the **2nd pharyngeal pouches**.

> [!warning] Diagram Alert
> differences between adult and child eustachian tube showing angle and length

#### Adult vs. Child Eustachian Tube
The anatomical differences between adults and children hold immense clinical significance.

| Feature | Adult | Child |
| :--- | :--- | :--- |
| **Length** | Longer (~36–40 mm) | Shorter |
| **Width** | Narrower | Wider |
| **Direction** | Angled downwards heavily | Straighter / more horizontal |
| **Clinical Vulnerability** | Lower risk of ascending infections | Higher risk of ascending infections |

#### Clinical Anatomy
*   **Otitis Media (Middle Ear Infection):** Infections easily pass from the throat to the middle ear through the Eustachian tube. This is much more common in children because their tube is **shorter, wider, and straighter**, providing an easier pathway for pathogens.
*   **Eustachian Catarrh:** Inflammation of the auditory tube, often secondary to an attack of the common cold or a sore throat. This causes a dull earache that is aggravated by swallowing due to the blockage of the tube. Pain can be relieved by nasal decongestant drops, which help to open the ostium.
*   **Tubal Tonsil Hypertrophy:** The pharyngeal opening (ostium) of the tube can be compressed or blocked by the enlargement of the tubal tonsil or adenoids (pharyngeal tonsils). This occlusion leads to middle ear problems (such as fluid accumulation or recurrent infections) and is a frequent cause of hearing difficulty in children.
*   **Pressure Imbalance:** When the tube is blocked (e.g., due to mucosal edema during a cold), an individual cannot equalize pressure in the middle ear, causing a feeling of fullness or "popping" during altitude changes.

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
