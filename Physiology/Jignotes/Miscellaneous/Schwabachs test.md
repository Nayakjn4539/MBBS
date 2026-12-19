---
status: pending
tags: []
subject: Physiology
topic: Miscellaneous
up: 1558
---

### Schwabach's Test

**Definition and Purpose**
Schwabach's test is a clinical tuning fork test used to evaluate [[hearing loss]] by assessing bone conduction. Unlike the Rinne test (which compares air to bone conduction in the same patient) or the Weber test (which tests for lateralization), the Schwabach test compares the bone conduction of the patient directly with that of a healthy subject (typically the examining physician, who must possess normal hearing).

> [!warning] Diagram Alert
> Illustration showing the examiner transferring a vibrating tuning fork from the patient's mastoid process to their own mastoid process to compare bone conduction duration

### Equipment Used
*   **Tuning fork**: Typically a 256 Hz or 512 Hz tuning fork is utilized, as these frequencies fall within the conversational voice range and are ideal for differentiating auditory deficits.

### Procedure
1. The examiner strikes the tuning fork to set it vibrating.
2. The base of the vibrating fork is placed firmly against the patient's mastoid process (the bony prominence behind the ear).
3. The patient is instructed to indicate exactly when the sound fades away and can no longer be heard.
4. The moment the patient signals that the sound has stopped, the examiner immediately transfers the base of the tuning fork to their own mastoid process.
5. The examiner notes whether they can still hear the residual vibrations. 
6. *Note: The process can also be performed in reverse—starting on the examiner's mastoid and transferring to the patient's—to confirm results.*

### Interpretation of Results

| Clinical Finding | Test Result (Terminology) | Explanation |
| :--- | :--- | :--- |
| **Normal Hearing** | **Normal Schwabach** (Equal) | Both the patient and the examiner hear the tuning fork for approximately the same duration. |
| **[[Sensorineural deafness]]** (Nerve deafness) | **Shortened Schwabach** | The patient stops hearing the sound *before* the normal-hearing examiner. This occurs because the patient has damage to the [[cochlea]], hair cells, or auditory nerve (eighth cranial nerve), raising their threshold for sound perception. |
| **[[Auditory Ossicles#Conduction Deafness\|Conduction deafness]]** (Conductive hearing loss) | **Prolonged Schwabach** | The patient hears the sound *longer* than the normal-hearing examiner. This paradoxical finding happens because the patient's conductive defect (e.g., in the [[tympanic membrane]] or [[auditory ossicles]]) blocks out ambient environmental noise. Without this masking effect from room noise, the patient perceives the bone-conducted vibrations longer than the examiner does. |

### Clinical Context: The Tuning Fork Triad
To accurately diagnose the nature of hearing defects, the Schwabach test is traditionally performed in conjunction with two other tests:
*   **Weber test**: The tuning fork is placed on the vertex of the skull to check if the sound lateralizes to one ear.
*   **Rinne test**: The tuning fork alternates between the mastoid process and the external auditory meatus to compare air conduction to bone conduction. 

*Mnemonic to remember the core principle of the test:*
> **S**chwabach = **S**ubject compared to **S**pecialist (Examiner).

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
