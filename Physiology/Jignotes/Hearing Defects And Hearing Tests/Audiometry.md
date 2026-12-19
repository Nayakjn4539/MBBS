---
status: pending
tags: []
subject: Physiology
topic: Hearing Defects And Hearing Tests
up: 1480
---

# Audiometry

### Audiometry and Hearing Assessment

Audiometry is the objective clinical assessment of hearing and auditory acuity using specialized electronic equipment known as an audiometer. It provides a quantifiable measure of the degree of [[Sensorineural Deafness|deafness]] and helps identify the exact tonal range affected by the deficit. 

#### Categories of Audiometric Tests
Hearing tests evaluated via audiometry are broadly classified into two categories: subjective hearing tests (which rely on patient responses) and objective hearing tests (which do not require active patient participation).

| Category | Specific Tests |
| :--- | :--- |
| **Subjective hearing tests** | [[Audiometry#Pure Tone Audiometry\|Pure tone audiometry]], Speech audiometry, Alternate binaural loudness balance test, Loudness discomfort level test, Tone decay test. |
| **Objective hearing tests** | Impedance measurements (e.g., tympanometry, intra-aural reflex measurements), Evoked responses (e.g., Electrocochleography, Brainstem auditory evoked responses). |

#### Pure Tone Audiometry
This is the most universally used subjective test for evaluating hearing and ruling out [[Auditory Ossicles#Conduction Deafness|conduction deafness]].
*   **Procedure**: The audiometer emits pure tones across various frequencies ranging from 250 Hz to 8000 Hz. The patient listens to these tones through earphones (to test air conduction) or via an electronic vibrator attached to the mastoid process (to test bone conduction).
*   **Testing Protocol**: The test is conducted in a soundproof room. Each ear is tested separately, typically beginning with the better ear. The threshold decibels for each tone are recorded.
*   **Masking**: When evaluating a patient with [[hearing loss]], the non-test ear must be masked. For air conduction, a broad-spectrum noise is used; for bone conduction, a narrow band of noise centered on the test frequency is used. This prevents the sound vibrations from traveling across the skull and being falsely detected by the untested, healthier ear.
*   **[[Audiometry|Audiogram]]**: The final recorded plot, known as an audiogram, graphs the hearing loss (in decibels) or the percentage of normal hearing against the tested sound frequencies.

> [!warning] Diagram Alert
> audiogram graphs comparing normal hearing thresholds against nerve deafness and conduction deafness patterns

#### Interpretation of the Audiogram
By comparing the air conduction and bone conduction thresholds, clinicians differentiate between the major types of deafness:
1.  **Nerve Deafness (Sensorineural Deafness)**: 
    *   Results from damage to the [[cochlea]], the auditory nerve, or central neural circuits.
    *   *Audiogram Pattern:* The patient shows a loss of ability to hear sound by **both** air conduction and bone conduction. 
    *   *Frequency loss:* Often affects high-frequency sounds more severely, typically due to damage at the base of the cochlea, which is a common manifestation of aging ([[presbycusis]]).
2.  **Conduction Deafness**:
    *   Results from impairment of the physical structures (e.g., [[tympanic membrane]], [[ossicles]]) that conduct sound into the inner ear.
    *   *Audiogram Pattern:* Loss of hearing is present in air conduction, but bone conduction remains relatively normal. Conditions like middle ear sclerosis prevent air transmission but allow direct bony transmission to the intact cochlea.

> **Mnemonic for Audiogram Interpretation:**
> **BAC** = **B**one is better than **A**ir = **C**onduction deafness.
> **ABC** = **A**ir and **B**one are both diminished = **C**ochlear (Nerve/Sensorineural) deafness.

#### Advanced Audiometric Techniques
*   **Speech audiometry**: Measures a patient's capacity to properly recognize and correctly repeat standardized lists of words presented at different intensities.
*   **Electrocochleography**: An objective test that captures the earliest evoked potentials generated within the cochlea and auditory nerve. It records the cochlear microphonic, summation potentials, and [[Action Potential|action potentials]] from the cochlear neuron. This test is particularly valuable for diagnosing [[Meniere's disease]], which shows a characteristic elevation in the ratio of summation potentials to action potentials.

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
