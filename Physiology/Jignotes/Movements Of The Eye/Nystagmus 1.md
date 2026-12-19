---
status: pending
tags: []
subject: Physiology
topic: Movements Of The Eye
up: 1448
---

# Nystagmus 1

### Nystagmus 

[[Nystagmus]] is defined as an involuntary, rhythmical, and oscillatory movement of the eyeball. It primarily functions as a compensatory reflex that maintains visual fixation on stationary points while the body or head rotates.

#### Components of Nystagmus
The movement of the eyes in nystagmus consists of two alternating phases:

| Component | Origin / Trigger | Characteristics |
| :--- | :--- | :--- |
| **Slow Phase** | Vestibular labyrinths | Eyes move slowly in the direction *opposite* to the rotation to maintain visual fixation (mediated by the vestibulo-ocular reflex). |
| **Fast Phase (Quick Component)** | Brainstem | Eyes quickly snap back to a new fixation point. **Clinical Note:** By convention, the *direction* of nystagmus is named based on the direction of this fast component. |

> [!warning] Diagram Alert
> A nystagmogram waveform showing the slow compensatory phase and the fast resetting saccadic phase of eye movement

#### Classification Based on Plane of Movement
Depending on the position of the head during rotation or the underlying pathology, the oscillatory movements can occur in different planes:
*   **Horizontal nystagmus:** Eyes move side-to-side in the horizontal plane.
*   **Vertical nystagmus:** Eyes move up and down (often seen when the head is tipped sideways during rotation or in specific brainstem lesions).
*   **Rotatory nystagmus:** Eyes exhibit a twisting or rotary motion (commonly seen when the head is tipped forward).

#### Physiological vs. Pathological Nystagmus

##### 1. Physiological Nystagmus
Occurs naturally in healthy individuals in response to movement or specific visual stimuli.
*   **Rotatory Nystagmus:** Occurs *during* rotation. The fast phase is in the same direction as the rotation.
*   **Postrotatory Nystagmus:** Occurs immediately *after* rotation stops, due to the inertial displacement of the cupula in the [[semicircular canals]]. The fast phase is in the opposite direction of the prior rotation.
*   **Optokinetic Nystagmus:** Occurs when watching moving objects (e.g., watching telephone poles go by from a moving train window).

##### 2. Pathological (Acquired or Congenital) Nystagmus
When nystagmus is seen at rest without any rotational or visual stimulus, it is a sign of underlying pathology. 
*   **Congenital Nystagmus:** Present at birth.
*   **Acquired Nystagmus:** Develops later in life due to lesions or toxicity.

**Common Causes of Acquired Nystagmus:**
*   **Labyrinthine/Vestibular Damage:** Temporal bone fracture affecting the semicircular canals, labyrinthitis, or [[Meniere's disease]].
*   **Cerebellar Lesions:** Damage to the flocculonodular lobe or the [[fastigial nucleus]].
*   **Central Nervous System Disorders:** [[Stroke and Rheumatic Heart Disease|Stroke]], head injury, or brain tumors.
*   **Demyelinating Diseases:** [[Multiple sclerosis]] (MS). 
    *   *Classic Triad:* Charcot's triad consists of nystagmus, [[intention tremor]], and scanning speech, which is highly indicative of multiple sclerosis or a severe cerebellar disorder.
*   **Toxicity/Drugs:** Intoxication with alcohol, [[sedatives]], or antiseizure drugs.

#### Clinical Evaluation and Diagnostic Tests
To assess the integrity of the vestibular system and identify the cause of nystagmus, several tests are utilized:

1.  **Electronystagmography (ENG):** Provides an accurate, objective recording and assessment of labyrinth functions and eye movements.
2.  **Bárány chair Rotation:** The patient is rotated in a specialized chair to artificially induce and observe the resulting rotatory and postrotatory nystagmus.
3.  **Caloric Test:** Involves introducing cold or warm water into the external auditory canal to stimulate the [[vestibular apparatus]] via convection currents in the endolymph.

> **Mnemonic: COWS (For Caloric Testing)**
> Used to remember the direction of the **fast phase** of normal nystagmus when water is placed in the ear canal:
> *   **C**old water $\rightarrow$ **O**pposite side
> *   **W**arm water $\rightarrow$ **S**ame side

> [!warning] Diagram Alert
> Schematic showing the procedure of the Caloric Test with cold and warm water pathways and the resulting direction of the fast phase of nystagmus (COWS mnemonic)

#### Therapeutic Management
There is no definitive cure for acquired nystagmus, and treatment heavily relies on managing the root cause.
*   **Treating Underlying Pathology:** Cessation of offending drugs, surgical removal of a brain tumor, or managing systemic diseases like multiple sclerosis.
*   **Pharmacological / Surgical Interventions:** 
    *   **[[Botulinum toxin]] (Botox):** Injections into the [[extraocular muscles]] can provide short-term temporary correction by paralyzing the muscles.
    *   **Rectus muscle surgery:** Utilized in certain cases to physically alter muscle tension and minimize oscillatory movements.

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
