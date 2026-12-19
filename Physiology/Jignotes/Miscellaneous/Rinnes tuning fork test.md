---
status: pending
tags: []
subject: Physiology
topic: Miscellaneous
up: 1556
---

# Rinnes tuning fork test

### Objective of the Rinne Test
The Rinne test is a bedside clinical examination used to evaluate [[hearing loss]] by comparing air conduction (AC) and bone conduction (BC). It is primarily utilized to distinguish between [[conductive hearing loss]] and [[sensorineural hearing loss]] in a patient. 

> [!warning] Diagram Alert
> Illustration showing the two steps of the Rinne test: 1) Base of a vibrating tuning fork placed on the mastoid process behind the ear, and 2) the prongs of the tuning fork held in the air near the external auditory meatus

### Procedure
The test is classically performed using a vibrating tuning fork (typically 256 Hz or 512 Hz):
1. **Testing Bone Conduction (BC):** The base of the vibrating tuning fork is firmly placed against the mastoid process behind the patient's ear. The patient is instructed to indicate exactly when the sound dies out. 
2. **Testing Air Conduction (AC):** As soon as the patient reports that the sound has stopped, the vibrating prongs are immediately moved to sit near the external auditory meatus (ear canal) without touching the skin. The patient is asked if the sound can be heard again.

### Physiological Basis
*   **Normal Mechanism:** Under normal physiological conditions, sound waves are more effectively transmitted to the [[cochlea]] via air (through the [[tympanic membrane]] and the chain of [[auditory ossicles]]) than through the dense bones of the skull. Therefore, normally, **air conduction > bone conduction**. 
*   **Conductive Defect:** If there is damage or obstruction in the conduction mechanism (e.g., punctured tympanic membrane, fluid in the [[middle ear]], or [[otosclerosis]]), the transmission of sound through the air pathway is severely impaired. In this scenario, the sound bypasses the middle ear and travels directly to the cochlea via the skull bones. 
*   **Sensorineural Defect:** If the [[inner ear]] or cochlear nerve is damaged, the ability to transmit impulses is impaired regardless of whether the vibrations reach the cochlea via air or bone. Because the relative efficiency of the two pathways remains unaltered, the normal ratio is preserved (AC > BC), even though the absolute threshold of hearing is diminished.

### Interpretation of Results

| Result | Observation | Clinical Significance |
| :--- | :--- | :--- |
| **Normal (Positive Rinne)** | The patient hears the vibration in the air *after* bone conduction is over (**AC > BC**). | Normal hearing or intact conduction apparatus. |
| **Abnormal (Negative Rinne)** | The sound is *not heard* when the tuning fork is moved near the ear canal (**BC > AC**). | Conductive hearing loss in the tested ear. |
| **Normal Ratio / Diminished (Positive Rinne)** | The patient hears the vibration in the air *after* bone conduction is over (**AC > BC**), but overall hearing time for both is reduced compared to a normal baseline. | Sensorineural hearing loss in the tested ear. |

### Mnemonic
**"Rinne under the Pinna"** 
*(Helps you remember that the final step of the Rinne test is holding the fork under the pinna, next to the ear canal, to test Air Conduction).*

**"AC > BC is Always Cool"** 
*(Always Cool = Normal physiology, where Air Conduction is greater than Bone Conduction).*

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
