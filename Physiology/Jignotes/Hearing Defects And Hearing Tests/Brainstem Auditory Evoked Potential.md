---
status: pending
tags: []
subject: Physiology
topic: Hearing Defects And Hearing Tests
up: 1481
---


# Brainstem Auditory Evoked Potential (BAEP)

### Overview
Brainstem Auditory Evoked Potential (BAEP), also known as Brainstem Auditory Evoked Responses (BAER), is a highly specialized and **objective hearing test**. It evaluates the transmission of electrical signals from the [[inner ear]] through the auditory pathway within the brainstem.

### Procedure
*   Electrodes are placed on the patient's scalp.
*   The ear is stimulated using **acoustic clicks**.
*   The resulting electrical activity (evoked potentials) generated in the [[cochlea]], auditory nerve, and brainstem is recorded.
*   **Five distinct waveforms (I to V)** are generated and recorded within the first **10 milliseconds** following the click stimulus.

> [!warning] Diagram Alert
> A graphical representation of the five distinct BAEP waveforms (I-V) plotted against time (10 milliseconds), alongside an anatomical illustration showing their corresponding generation sites in the brainstem

### The 5 Waveforms and Their Origins
Each of the five recorded waves corresponds to a specific anatomical structure along the central auditory pathway. 

| Waveform | Anatomical Origin (Generator Site) |
| :--- | :--- |
| **Wave I** | Auditory nerve (8th Cranial Nerve) |
| **Wave II** | Cochlear nucleus |
| **Wave III** | Superior olivary nucleus |
| **Wave IV** | Lateral lemniscus |
| **Wave V** | Inferior colliculi |

> **Mnemonic to remember the BAEP Wave Origins (I to V):**
> **A**ll **C**ats **S**ing **L**oud **I**nstruments
> *   **A**ll = **A**uditory nerve (Wave I)
> *   **C**ats = **C**ochlear nucleus (Wave II)
> *   **S**ing = **S**uperior olivary nucleus (Wave III)
> *   **L**oud = **L**ateral lemniscus (Wave IV)
> *   **I**nstruments = **I**nferior colliculi (Wave V)

### Clinical Significance and Application
The absence, delayed latency, or reduced amplitude of any specific waveform directly indicates a lesion or defect at the anatomical area that gives rise to that wave. 

BAEP is highly valuable in clinical diagnostics for the following scenarios:
*   **Hearing Assessment in Pediatric Patients:** It is an excellent tool for assessing [[sensorineural hearing loss]] in infants, small children, or uncooperative patients, as it does not require subjective responses.
*   **Lesion Localization:** Accurately localizes brainstem lesions and helps diagnose tumors at various levels of the auditory pathway (e.g., [[Acoustic Neuroma and CPA Tumors|acoustic neuroma]]).
*   **Severe Neurological Deficits:** Used extensively in the evaluation of [[coma]] and for the confirmation of brain death.
*   **Cerebrovascular Events:** Helps in assessing the impact of strokes affecting the brainstem.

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
