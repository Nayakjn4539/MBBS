---
status: Done
tags: []
subject: Forensic Medicine
topic: Identification
up: 36
---

# Poroscopy

### Poroscopy (Locard's Method)

**Definition**
Poroscopy is the specialized study of the number, size, shape, and relative position of the **pores of sweat glands** located on the friction ridges of the palmar surface of the hands and the plantar surface of the feet.

**History and Origin**
*   It was established and developed by the French criminologist **Edmond Locard** in 1912.
*   He demonstrated that like ridge patterns, the pores are also unique to an individual.

**Basic Principles**
1.  **Permanence:** The pores are permanent and immutable. They appear during intrauterine life and remain unchanged in position and shape until the skin is destroyed by decomposition after death.
2.  **Individuality:** No two individuals have the same pattern of pores.
3.  **Abundance:** There are approximately **9 to 18 pores per centimeter** of a ridge (some sources state 20–40 pores per cm).

**Parameters Studied**
When examining pores for identification, the following characteristics are compared:
*   **Size** of the pores (diameter).
*   **Shape** of the pores (round, elliptical, oval, square, or rhomboid).
*   **Number** (frequency) of pores per unit length of the ridge.
*   **Relative Position** of the pores on the ridge.

**Methodology**
*   **Comparison:** The pores in a latent print found at a crime scene are compared with an inked impression taken from the suspect.
*   **Enlargement:** Because pores are microscopic, the prints must be photographed and enlarged (photomicrography) to massive scales to visualize the pore details clearly.

**Medicolegal Importance**
*   **Fragmentary Prints:** Poroscopy is extremely valuable when only a **fragment** of a fingerprint is available (partial prints). In such cases, the number of ridge characteristics (minutiae) may be insufficient for a standard [[Dactylography]] match (usually requiring 8–16 points). However, a small fragment may contain hundreds of pores, providing enough data for positive identification.
*   **Corroboration:** It serves as a corroborative evidence to support fingerprint identification.

**Limitations**
*   **Print Quality:** It requires very high-quality latent prints. If the ink is too thick (smudged) or the pressure applied is too high, the pores may get obscured or filled, making analysis impossible.
*   **Technical Difficulty:** It is technically more difficult and time-consuming than standard ridge analysis.

---
**Mnemonic to remember parameters of Poroscopy: "PORES"**
*   **P** - **P**osition (Relative)
*   **O** - **O**utline (Shape)
*   **R** - **R**atio/Size
*   **E** - **E**ternity (Permanent)
*   **S** - **S**weat glands (Origin)
---

> [!warning] Diagram Alert
> magnified view of a fingerprint ridge showing distinct white dots (sweat pores) along the black ridge lines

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
