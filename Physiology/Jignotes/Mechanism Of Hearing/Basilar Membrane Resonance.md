---
status: pending
tags: []
subject: Physiology
topic: Mechanism Of Hearing
up: 1465
---

# Basilar Membrane Resonance

### Mechanism of Basilar Membrane Resonance

When sound waves are transmitted to the inner ear, movements of the stapes footplate set up a series of traveling waves in the perilymph of the scala vestibuli. These fluid waves exert pressure that depresses the basilar membrane, initiating a specific pattern of vibration.

*   **The Traveling Wave:** As the wave moves along the [[cochlea]] from the base toward the apex, its amplitude gradually increases to a maximum peak and then drops off rapidly.
*   **Reaching the Resonant Point:** The wave reaches its maximum height at the exact portion of the basilar membrane that possesses a natural resonant frequency matching the incoming sound frequency. 
*   **Energy Dissipation:** At this specific point of resonance, the basilar membrane vibrates back and forth with extreme ease. The energy of the sound wave is completely dissipated here, meaning the wave "dies" at this location and fails to travel any further down the membrane. 
*   **Receptor Activation:** The maximal bowing of the basilar membrane at the resonant point causes the maximum shearing force on the stereocilia of the overlying hair cells within the [[organ of Corti]], leading to their optimal depolarization and excitation.

### Tonotopic Organization of the Basilar Membrane

The mechanical and structural characteristics of the basilar membrane change progressively along its length, which allows it to act as a highly precise **pitch discriminator**.

1.  **Base of the Cochlea:** The membrane is narrow and highly stiff. It resonates best with **high-frequency sounds** (e.g., up to 20,000 cycles/sec).
2.  **Apex of the Cochlea:** Near the helicotrema, the membrane is wide and highly compliant (floppy). It resonates best with **low-frequency sounds** (e.g., down to 20 cycles/sec).
3.  **Middle of the Cochlea:** Resonates with intermediate frequencies.

> [!warning] Diagram Alert
> Schematic of an uncoiled cochlea showing the basilar membrane tapering from a narrow, stiff base to a wide, flexible apex, with specific sound frequencies mapped to their respective resonant points

### The Place Principle of Sound Frequency

The [[central nervous system]] relies primarily on the location of maximal vibration to decipher the pitch of a sound.

*   **Spatial Encoding:** Because specific frequencies peak at specific physical locations along the basilar membrane, sound is spatially mapped. This is known as **place coding** or the place theory of hearing.
*   **Neural Transmission:** Excitation of hair cells at a specific locus stimulates a specific subset of auditory nerve fibers.
*   **Cortical Mapping:** This spatial organization is preserved throughout the auditory pathways, all the way to the [[primary auditory cortex]], ensuring that the brain interprets signals from the base of the cochlea as high pitch and signals from the apex as low pitch.

### Summary of Frequency Discrimination

| Frequency Type | Resonance Location on Basilar Membrane | Physical Characteristics of the Membrane |
| :--- | :--- | :--- |
| **High-Frequency** | Near the Base (closest to the oval window and stapes) | Narrow, Stiff, Taut |
| **Intermediate-Frequency**| Middle of the cochlea | Intermediate width and stiffness |
| **Low-Frequency** | Near the Apex (closest to the helicotrema) | Wide, Compliant, Floppy |

**Mnemonic to remember Basilar Membrane mapping:**
*Think of the alphabet and physical properties!*
*   **B**ase = **B**rittle & Stiff ➔ Detects **H**igh Pitch (**B** ➔ **H**)
*   **A**pex = **A**mple & Floppy ➔ Detects **L**ow Pitch (**A** ➔ **L**)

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
