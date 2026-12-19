---
status: pending
tags: []
subject: Physiology
topic: Cerebellum
up: 1306
---

# Cerebellar Lesions

### Pathophysiology of Cerebellar Lesions

The cerebellum is responsible for coordinating the rate, range, force, and direction of movement, acting as a damping system for the motor control system. When damaged, the brain cannot accurately predict how far movements will go, causing an overshoot of intended marks. To cause severe and persisting dysfunction, a cerebellar lesion usually must involve one or more of the [[deep cerebellar nuclei]] ([[dentate nucleus]], [[interposed nucleus]], or [[fastigial nucleus]]). Because the circuitry of the cerebellum serves to modulate the excitatory output of these deep nuclei, lesions characteristically result in profound motor and postural deficits rather than outright paralysis.

> [!warning] Diagram Alert
> Tracing of abnormal hand movements showing dysmetria and the oscillatory pattern of an intention tremor as the hand approaches a target

### Major Clinical Features of Cerebellar Lesions

Lesions of the cerebellum present with classical signs primarily affecting movement, equilibrium, and [[muscle tone]].

*   **Ataxia**: Marked incoordination resulting from errors in movement programming. It frequently manifests as gait ataxia, where the patient walks with a wide-based, unsteady, "drunken" stance. Many hereditary forms exist, such as [[Friedreich ataxia]] and Machado-Joseph disease.
*   **[[Dysmetria]] and Past Pointing**: The inability of the subconscious motor system to predict the precise distance of a movement. The limb overshoots the intended mark (past pointing), prompting the conscious brain to overcompensate in the opposite direction.
*   **[[Intention Tremor]]**: An oscillatory tremor that occurs during voluntary movement. It typically increases in magnitude as the limb approaches its target. 
*   **[[Dysdiadochokinesia]]**: The impaired ability to execute rapid alternating movements smoothly, such as the rapid supination and pronation of the arm. 
*   **[[Decomposition of movement]]**: Complex, multi-joint voluntary movements are broken down and performed in a series of discrete, jerky steps rather than as a single smooth sequence.
*   **Hypotonia**: Diminished muscle tone is a hallmark of cerebellar damage, with the exception of lesions specifically in the anterior vermis, which can cause rigidity. 
*   **Pendular knee jerk**: A direct clinical sign of hypotonia. When the patellar tendon is struck, the normal damping mechanism is absent, causing the lower leg to swing back and forth several times like a pendulum.
*   **Rebound phenomenon**: An inability to stop a movement promptly. If a patient pulls their forearm against the examiner's resistance and the examiner suddenly lets go, the patient's arm will fly backward, unable to appropriately check the contraction.
*   **Scanning speech**: Also known as lalling speech, it is characterized by slow, slurred, and disjointed syllables resulting from the incoordination of the muscles used for phonation.
*   **[[Nystagmus]]**: An involuntary, rhythmical, oscillatory movement of the eyeball frequently seen in cerebellar diseases due to impaired coordination of [[extraocular muscles]].

### Charcot's Triad of Cerebellar Disease

A classic combination of signs heavily associated with cerebellar dysfunction (frequently seen in [[multiple sclerosis]] and disseminated sclerosis):
1.  **Nystagmus**
2.  **Intention tremor**
3.  **Scanning speech**

### Summary of Cerebellar Signs

| Clinical Sign | Mechanism / Presentation |
| :--- | :--- |
| **Ataxia** | Unsteady, wide-based gait and generalized lack of motor coordination. |
| **Dysmetria** | Overshooting or undershooting a target due to poor distance estimation. |
| **Intention Tremor** | Shaking during voluntary movement that worsens near the endpoint. |
| **Dysdiadochokinesia** | Inability to perform rapid, alternating movements smoothly. |
| **Hypotonia** | Flaccid muscles yielding a pendular reflex. |
| **Rebound Phenomenon** | Inability to brake a contracting muscle when resistance is removed. |

> **Mnemonic for Cerebellar Lesions: DANISH**
> **D**ysdiadochokinesia / **D**ysmetria
> **A**taxia
> **N**ystagmus
> **I**ntention tremor
> **S**canning speech / **S**lurred speech
> **H**ypotonia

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
