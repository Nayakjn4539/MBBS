---
status: pending
tags: []
subject: Physiology
topic: Functional Anatomy And Functions Of The Ear
up: 1449
---

# External Ear and Pinna

### Functional Anatomy of the [[External Ear]]

The external ear is the outermost anatomical division of the auditory system. Its primary role is to capture environmental sound waves, modify them acoustically, and direct them toward the [[tympanic membrane]] (eardrum) for mechanical transduction.

#### Components of the External Ear
1. **Pinna (Auricle):** The prominently visible, cartilaginous, funnel-shaped structure attached to the side of the head. It features distinct anatomical landmarks, including the outer rim known as the helix and the inferior fleshy portion called the earlobe.
2. **External auditory meatus (Auditory Canal):** The tubular conduit extending from the pinna to the tympanic membrane. It serves as the physical channel through which sound pressure waves travel to reach the [[middle ear]].

> [!warning] Diagram Alert
> Schematic diagram of the external ear showing the detailed anatomy of the pinna (including the helix and earlobe), the external auditory meatus, and its termination at the tympanic membrane.

### Physiological Functions of the External Ear and Pinna

* **Collection and Direction of Sound:** The intricate, funnel-like architecture of the pinna effectively gathers sound waves from the external environment and channels them directly into the external auditory meatus.
* **[[Sound localization]]:** The structural asymmetry of the pinna (curved slightly forward) creates subtle acoustic filtering. Because of this shape, sound waves arriving from the rear of the head differ in quality and frequency profile compared to sounds arriving from the front. The brain uses these spectral cues to determine the spatial origin of the sound (front-to-back localization).
* **Acoustic Amplification:** The combined anatomical shapes of the pinna and the external auditory meatus function together as a natural acoustic horn. This configuration produces an approximate **15 dB increase** in sound intensity before the waves even reach the tympanic membrane.
* **Resonance:** The human external auditory meatus acts as a closed-tube resonator with a natural resonant frequency of approximately **3500 Hz**. This acoustic resonance significantly lowers the perceptual threshold for sounds within this specific frequency band, which is critical because it overlaps with the frequency range of human speech.
* **Tissue Protection:** The epithelial lining of the external auditory meatus contains specialized glands that secrete **cerumen** (earwax). This waxy, protective substance serves to trap dust, foreign particulates, and pathogens, preventing them from impacting or infecting the delicate tympanic membrane.

### Summary of External Ear Structures and Functions

| Anatomical Structure | Primary Physiological Role | Key Features & Significance |
| :--- | :--- | :--- |
| **Pinna (Auricle)** | Sound capture and sound localization | Forward curvature alters sound quality to help the brain distinguish front vs. rear sound origins. |
| **External auditory meatus** | Sound transmission and resonance | Amplifies sound intensity by ~15 dB; provides natural resonance at ~3500 Hz; secretes protective cerumen. |
| **Tympanic membrane** | Signal boundary and mechanical transduction | Separates the external ear from the middle ear; vibrates in response to sound pressure waves. |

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
