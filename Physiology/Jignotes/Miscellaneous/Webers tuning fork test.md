---
status: pending
tags: []
subject: Physiology
topic: Miscellaneous
up: 1557
---

# Webers tuning fork test

### Weber's Test
The Weber's test is a widely used clinical auditory assessment designed to evaluate the magnitude of [[hearing loss]] and help distinguish between [[conductive hearing loss]] and [[sensorineural hearing loss]]. 

#### Equipment and Procedure
* **Equipment:** A tuning fork (typically vibrating at 256 Hz or 512 Hz).
* **Method:** The base of the vibrating tuning fork is placed firmly on the midline of the patient's head, commonly on the vertex of the skull or the middle of the forehead.
* **Assessment:** The patient is asked to localize the sound and indicate where they hear it best (e.g., equally in both ears, or lateralized to the right or left ear).

> [!warning] Diagram Alert
> flowchart showing the procedural steps and interpretation pathways for the weber test

#### Physiological Basis of the Test
The test relies on the difference between air conduction and bone conduction of sound waves:
* **Bone Conduction:** The vibration from the tuning fork travels directly through the skull bones to the [[cochlea]], bypassing the external and middle ear structures.
* **[[Auditory Masking]]:** In a normal ear, environmental noise is transmitted via ossicular conduction along with the sound the person is focusing on, which tends to partially mask bone-conducted sounds.
* **Lack of Masking Effect:** In an ear with a conductive defect, this ambient environmental noise cannot properly reach the [[inner ear]]. Therefore, the masking effect is absent, making the bone-conducted vibrations from the tuning fork appear significantly louder in the diseased ear.

#### Interpretation of Results

| Clinical Finding | Interpretation | Underlying Mechanism & Common Causes |
| :--- | :--- | :--- |
| **Sound is heard equally in both ears** | Normal (or equal bilateral hearing loss) | Sound safely and equally activates the [[organ of Corti]] on both sides. |
| **Sound lateralizes to the DEAF (diseased) ear** | Conductive hearing loss (in the diseased ear) | Sound is louder on the affected side because the masking effect of environmental noise is absent. Common causes include a punctured tympanic membrane, fluid in the middle ear, [[otosclerosis]], or a disrupted ossicular chain. |
| **Sound lateralizes to the NORMAL (healthy) ear** | Sensorineural hearing loss (in the diseased ear) | The affected inner ear or nerve cannot properly transmit impulses regardless of whether sound reaches it via air or bone. Damage lies in the organ of Corti, the cochlear nerve, or the [[cochlear nuclei]]. |

#### Easy to Remember Mnemonic
To easily recall how to interpret lateralization in the Weber's test:
**"Weber walks to the Wax, or the Winner"**
* **Wax:** In *conductive* loss (e.g., impacted wax), the sound lateralizes to the *affected/blocked* ear. 
* **Winner:** In *sensorineural* loss, the sound lateralizes to the *normal* ("winning") ear.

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
