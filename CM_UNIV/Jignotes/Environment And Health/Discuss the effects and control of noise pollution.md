---
status: pending
tags: []
subject: Community medicine
topic: Environment And Health
up: 470
---

# Discuss the effects and control of noise pollution

### <u>Definition and Properties of Noise</u>
Noise is universally defined as "unwanted sound," or more practically, as the *"wrong sound, in the wrong place, at the wrong time"*. 

The two primary properties of noise are:
1. **Loudness (Intensity):** Measured in decibels (dB).
2. **Frequency (Pitch):** Measured in Hertz (Hz). The human ear can perceive frequencies between 20 to 20,000 Hz.

| **Sound Source / Effect** | **Sound Level (dB)** |
| :--- | :--- |
| Whispering | 20–30 dB |
| Normal conversation | 60–70 dB |
| Maximum recommended limit (Daily tolerance without damage) | 85 dB |
| Heavy street traffic | 60–80 dB |
| Tympanic membrane rupture / Threshold of pain | 140–160 dB |

---

### <u>Effects of Noise Pollution</u>

To remember the effects of noise pollution, use the funny mnemonic: **"SAD SHEEP"**

*   **S** – **S**peech Interference
*   **A** – **A**nnoyance
*   **D** – **D**eafness & Auditory Fatigue
*   **S** – **S**leep Disturbance 
*   **H** – **H**eart Rate & Blood Pressure Rise
*   **E** – **E**fficiency Reduction
*   **E** – **E**conomic Losses
*   **P** – **P**hysiological & Visual Changes

**1. Auditory Effects**
*   **Auditory Fatigue:** Typically appears in the 90 dB region and is greatest at the 4000 Hz frequency. It presents with side effects like whistling or buzzing in the ears (tinnitus).
*   **Deafness (Hearing Loss):**
    *   *Temporary Threshold Shift (TTS):* Results from a specific, short-term exposure. The disability usually disappears within 24 hours of resting the ears. It most commonly affects the 4000 to 6000 Hz frequency range.
    *   *Permanent Threshold Shift (PTS):* Progresses constantly after repeated or continuous exposure to noise levels around 100 dB. Inner ear damage varies from minor hair cell destruction in the organ of Corti to complete loss.
    *   *Tympanic Rupture:* Acute exposure to sounds >160 dB causes permanent, immediate hearing loss due to eardrum rupture.

**2. Non-Auditory Effects**
*   **Interference with Speech:** Noise primarily interferes with speech communication in the 300–500 Hz range. 
*   **Annoyance:** A psychological response characterized by irritation, impatience, and short-temperedness, particularly in neurotic or sensitive individuals.
*   **Efficiency:** A noisy environment diminishes mental concentration and work output. Conversely, reducing noise significantly boosts worker efficiency.
*   **Physiological Changes:** Noise acts as a systemic stressor, causing a rise in blood pressure, intracranial pressure, heart rate, and sweating. It also induces giddiness, nausea, and severe fatigue.
*   **Visual Disturbances:** Surprising to many, noise causes pupillary narrowing, impairs color perception, and reduces night vision.
*   **Economic Losses:** Noise-induced hearing loss poses a massive financial burden to industries via compensation and lost productivity.

> [!warning] Diagram Alert
> Flowchart depicting the auditory (TTS, PTS, fatigue) and non-auditory effects of noise pollution on the human body, alongside a classic audiogram showing the characteristic 4000 Hz dip of noise-induced hearing loss

---

### <u>Control of Noise Pollution</u>

To remember the control measures for noise pollution, use the mnemonic: **"POLICE"**

*   **P** – **P**lanning of Cities
*   **O** – **O**ccupational Protection
*   **L** – **L**egislation
*   **I** – **I**nsulation of Buildings
*   **C** – **C**ontrol of Vehicles
*   **E** – **E**ducation

**1. Planning of Cities:** 
*   Implement strict zoning laws separating residential areas from industrial and transport zones.
*   Establish wide *green belts* (thickly planted trees and bushes) between main roads and homes, keeping house fronts at least 15 meters away from the road. 
*   Widen main streets to dilute the noise penetration into dwellings.

**2. Occupational Protection:** 
*   Workers consistently exposed to noise >85 dB (in frequency bands above 150 Hz) must be provided with hearing protection like earplugs or earmuffs.
*   Ensure regular rotation of workers from noisy areas to quieter posts.
*   Conduct periodic audiogram check-ups.

**3. Legislation:** 
*   Enforce state and national laws controlling noise sources (e.g., Noise Pollution Regulation and Control Rules). 
*   Ensure legal provisions for worker compensation if they suffer a loss in the ability to understand speech.

**4. Insulation of Buildings:** 
*   Acoustic insulation is best achieved by constructing detached buildings rather than continuous blocks. 
*   Use sound-absorbing materials (acoustic tiles, double-glazed windows) and prohibit noisy domestic installations.

**5. Control of Vehicles:** 
*   Ban heavy vehicles from entering narrow or residential streets.
*   Strictly prohibit the indiscriminate use of pressure horns.

**6. Education:** 
*   Public participation is crucial. Utilize all mass media channels to highlight the dangers of noise as a severe community hazard.

---

### <u>Clinical Relevance</u>
*   **Audiometry in Occupational Health:** When conducting a routine audiogram for an industrial worker (e.g., a boiler factory worker), a characteristic **"dip" at the 4000 Hz frequency** is the hallmark diagnostic sign of noise-induced hearing loss (Occupational Deafness).
*   **Cardiovascular Health:** Chronic noise pollution acts as a potent psychosocial and physical stressor. Elevated catecholamine levels from continuous noise exposure contribute significantly to the pathogenesis of **essential hypertension** and **coronary artery disease**.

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
