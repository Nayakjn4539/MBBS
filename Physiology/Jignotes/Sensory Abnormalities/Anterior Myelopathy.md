---
status: pending
tags: []
subject: Physiology
topic: Sensory Abnormalities
up: 1211
---

# Anterior Myelopathy

Anterior myelopathy (also closely associated with anterior spinal artery syndrome) occurs due to damage, ischemia, or infarction affecting the anterior two-thirds of the spinal cord. This region contains critical descending motor tracts and ascending sensory tracts, while the posterior third is spared.

#### Pathophysiology
The damage primarily affects the anterior and lateral white matter funiculi and the anterior gray horns of the spinal cord. The selective nature of the lesion leads to a characteristic pattern of neurological deficits known as **dissociated sensory loss** combined with specific motor deficits. 

The major tracts affected include:
*   **Corticospinal tract**: Responsible for voluntary motor control.
*   **Spinothalamic tract** (Anterolateral system): Responsible for transmitting pain sensation and temperature sensation.

The major tract spared is:
*   **Dorsal column pathway** (Posterior columns): Responsible for proprioception, vibration sense, and fine touch.

#### Clinical Features
The clinical presentation of anterior myelopathy is defined by the specific spinal tracts involved:

1.  **Sensory Deficits (Dissociated Anesthesia)**
    *   **Lost:** Bilateral loss of pain sensation and temperature sensation below the level of the lesion. This happens because the spinothalamic tract is located in the anterolateral portion of the spinal cord and is damaged.
    *   **Spared:** Proprioceptive sensations, vibration sense, and discriminative touch remain completely intact. These sensations are carried by the posteriorly located dorsal column pathway, which receives its blood supply separately and remains unaffected.

2.  **Motor Deficits**
    *   Bilateral **spastic paralysis** occurs below the level of the lesion due to the destruction of the descending **corticospinal tract** (an upper motor neuron lesion).
    *   At the exact level of the lesion, there may be a bilateral flaccid paralysis due to damage to the anterior horn cells (lower motor neuron lesion).

> [!warning] Diagram Alert
> cross section of the spinal cord highlighting the damaged anterior two thirds involving the corticospinal and spinothalamic tracts while showing the spared dorsal columns

#### Summary of Neurological Deficits

| Neurological Function | Tract Involved | Status in Anterior Myelopathy |
| :--- | :--- | :--- |
| **Pain and temperature sensation** | Spinothalamic tract | **Lost** (bilaterally below lesion) |
| **Voluntary motor control** | Corticospinal tract | **Lost** (spastic paralysis below lesion) |
| **Proprioception and vibration sense** | Dorsal column pathway | **Preserved** (Intact) |
| **Fine touch** | Dorsal column pathway | **Preserved** (Intact) |

> **Mnemonic:** 
> To remember what is affected in Anterior Myelopathy, remember **"Anterior Loses Action and Agony, but keeps Awareness"**
> *   **Action:** Motor control is lost (corticospinal tract).
> *   **Agony:** Pain and temperature sensation is lost (spinothalamic tract).
> *   **Awareness:** Proprioception (position awareness) is kept safe (dorsal column pathway).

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
