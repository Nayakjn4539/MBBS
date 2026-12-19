---
status: pending
tags: []
subject: Physiology
topic: Vestibular Apparatus
up: 1315
---

# Nystagmus

### Definition and General Characteristics

Nystagmus is the characteristic involuntary, rhythmical, and oscillatory movement of the eyeball. It primarily functions as a compensatory reflex to maintain visual fixation on stationary points while the body or head rotates.

*   **Naming Convention:** By convention, the direction of nystagmus is identified by the direction of its **quick component** (fast phase).
*   **Planes of Movement:** 
    *   **Horizontal:** The most frequent plane (eyes move side-to-side).
    *   **Vertical:** Occurs when the head is tipped sideways during rotation.
    *   **Rotatory:** Occurs when the head is tipped forward during rotation.

### Mechanism and Components of Nystagmus

Nystagmus consists of two distinct phases working together to stabilize vision. When rotation begins, the eyes engage in a biphasic movement governed by the vestibulo-ocular reflex.

| Phase | Speed | Origin / Control Center | Physiological Action |
| :--- | :--- | :--- | :--- |
| **Slow Component** | Slow | Initiated by impulses from the vestibular labyrinths | Eyes move in the *opposite* direction of body rotation to maintain visual fixation. |
| **Quick Component** | Fast | Triggered by centers in the brainstem | Eyes quickly snap back to a new fixation point once the limit of the slow movement is reached. |

> [!warning] Diagram Alert
> mechanism of physiological nystagmus showing the slow and fast phases during body rotation

### Types of Physiological Nystagmus

1.  **Rotatory Nystagmus:** Occurs *during* rotation. The direction of the quick component is the *same* as the direction of the rotation.
2.  **Postrotatory Nystagmus:** Occurs immediately *after* rotation is stopped. The sudden halt causes displacement of the cupula due to fluid inertia. The direction of this nystagmus is in the *opposite* direction of the prior rotation.

### Clinical Assessment: The Caloric Test

Caloric stimulation is a highly effective diagnostic tool used to test the integrity of the vestibular labyrinth and the vestibulo-ocular reflex pathways. 

*   **Procedure:** [[Semicircular canals]] are stimulated by instilling either warm (40°C) or cold (30°C) water into the external auditory meatus. To avoid causing nystagmus, vertigo, and nausea when simply irrigating the ear canals for infections, the fluid should ideally be at body temperature.
*   **Mechanism:** The temperature difference sets up convection currents within the endolymph, leading to the consequent motion of the cupula.

**Mnemonic to Remember Caloric Responses:**
> **COWS** 
> **C**old water nystagmus is **O**pposite side.
> **W**arm water nystagmus is **S**ame side.

| Water Temperature | Nystagmus Direction (Fast Phase) | Diagnostic Finding in Unilateral Lesions |
| :--- | :--- | :--- |
| **Cold (30°C)** | Bears toward the **Opposite** ear | Reduced or absent nystagmus on the lesioned side |
| **Warm (40°C)** | Bears toward the **Same** ear | Reduced or absent nystagmus on the lesioned side |

### Pathological Nystagmus

When nystagmus is observed at rest (without rotational or caloric stimulation), it is a hallmark sign of pathology. It can persist for hours and profoundly disrupt vision and balance.

#### Classification
*   **Congenital Nystagmus:** Seen at birth or shortly after.
*   **Acquired Nystagmus:** Occurs later in life due to underlying neurological or structural damage.

#### Etiology of Acquired Nystagmus
*   **Trauma:** Acute temporal bone fracture affecting the semicircular canals or head injury.
*   **Central Nervous System Lesions:** Damage to the flocculonodular lobe or [[fastigial nucleus]] of the cerebellum, [[Stroke and Rheumatic Heart Disease|stroke]], or brain tumors.
*   **Demyelinating Diseases:** [[Multiple sclerosis]].
*   **Pharmacological / Toxic:** Induced by drugs (especially antiseizure drugs, [[sedatives]]), or alcohol intoxication.
*   **Charcot's Triad:** Nystagmus is a classic component of Charcot's triad (along with [[intention tremor]] and scanning speech), highly indicative of cerebellar disorder or disseminated sclerosis.

### Therapeutic Highlights and Management

There is no definitive cure for acquired nystagmus itself; clinical management heavily relies on treating the primary underlying cause (e.g., ceasing ototoxic drugs, surgical excision of a tumor). 

**Symptomatic Management Options:**
1.  **Pharmacological Paralysis:** Short-term correction can be achieved via localized injections of [[botulinum toxin]] (Botox) into the [[extraocular muscles]] to paralyze them and halt the jerky movements.
2.  **Surgical Intervention:** Rectus muscle surgery has been utilized successfully to correct certain cases of acquired nystagmus by altering muscle tension.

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
