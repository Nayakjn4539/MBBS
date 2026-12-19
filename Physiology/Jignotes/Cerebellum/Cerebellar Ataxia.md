---
status: pending
tags: []
subject: Physiology
topic: Cerebellum
up: 1298
---

# Cerebellar Ataxia

Cerebellar Ataxia is a profound defect in coordination characterized by errors in the rate, range, force, and direction of voluntary movement. It is the hallmark clinical manifestation of a cerebellar disorder. Because the cerebellum influences all components of movement, cerebellar lesions manifest with diverse motor deficits, notably sparing patients from true paralysis or gross sensory loss.

#### Pathophysiology and Localization
The severity and duration of cerebellar ataxia depend heavily on the anatomical site of the lesion within the cerebellum:
*   **Cerebellar Cortex Lesions:** If the disease process is restricted solely to the cerebellar cortex, the resulting ataxia is typically temporary.
*   **[[Deep Cerebellar Nuclei]] Lesions:** If the lesion involves the deep cerebellar nuclei (such as the [[dentate nucleus]], emboliform nucleus, globose nucleus, or [[fastigial nucleus]]), the resulting ataxia is severe and almost permanent.
*   **Spinocerebellar Tract Lesions:** Ataxia can also result from lesions in the [[spinocerebellar tracts]], as continuous feedback information from moving body parts to the cerebellum is essential for the precise timing and termination of movements.

#### Hereditary Ataxias
Many forms of ataxia are inherited genetic disorders (often resulting from expanded trinucleotide repeats). Currently, there is no cure for these hereditary ataxias. Major examples include:
*   **[[Friedreich ataxia]]:** Associated with GAA repeats affecting the protein frataxin.
*   **[[Spinocerebellar ataxia]] (Types 1, 2, 3, 6, and 7):** Associated with CAG repeats affecting various proteins (e.g., ataxin, calcium channel subunits). 
*   **Machado-Joseph disease:** A specific type of spinocerebellar ataxia (Type 3).

> [!warning] Diagram Alert
> neural pathways showing the connections of the spinocerebellar tracts to the cerebellar cortex and deep cerebellar nuclei

### Clinical Features of Cerebellar Disease

The motor abnormalities associated with cerebellar damage present as a constellation of classic signs, generally occurring on the ipsilateral side of the lesion.

| Clinical Feature | Description and Pathophysiological Basis |
| :--- | :--- |
| **[[Dysmetria]]** | Inability to judge distance, leading to overshooting (past-pointing) or undershooting an intended mark. It occurs because the subconscious motor control system cannot predict how far movements will go. |
| **[[Intention Tremor]]** | An oscillating tremor that appears during voluntary movement and increases in magnitude as the target is approached. It is absent at rest. |
| **[[Dysdiadochokinesia]]** | The inability to execute rapid, alternating movements smoothly (e.g., rapid alternating supination and pronation of the forearm). |
| **[[Decomposition of movement]]** | Complex movements involving multiple joints cannot be performed simultaneously. The patient dissects the complex movement and performs it in a series of slow, discrete, separate steps. |
| **Rebound phenomenon** | Inability to stop a movement promptly. If a patient flexes the forearm against resistance and the resistance is suddenly removed, the arm flies backward in a wide arc because the antagonist muscles fail to engage in time. |
| **Hypotonia** | Diminished [[muscle tone]] resulting from the loss of the normal facilitatory influence of the cerebellum on the motor cortex and brainstem motor nuclei. |
| **Pendular knee jerk** | A manifestation of hypotonia. When the patellar tendon is struck, the lower leg swings back and forth multiple times like a pendulum, lacking the normal highly damped oscillation. |
| **Drunken gait** | An unsteady, wide-based stance and reeling gait, reflecting impaired equilibrium and balance (often localizing to the [[vestibulocerebellum]]). |
| **Scanning speech** | A defect in the skilled movements of speech muscles. Speech becomes slow, slurred, and disjointed. The patient "scans" syllables, resulting in a baby-like or "lalling" speech pattern. |
| **[[Nystagmus]]** | Involuntary, rhythmical, oscillatory movement of the eyeball. Frequently caused by a defect in the vestibulo-ocular reflex and damage to the flocculonodular lobe. |

#### Charcot's Neurologic Triad
A classic triad of symptoms seen in patients with severe cerebellar disorder or disseminated sclerosis (such as [[Multiple Sclerosis]] affecting cerebellar pathways). It consists of:
1.  **Nystagmus**
2.  **Intention tremor**
3.  **Scanning speech**

> **Mnemonic for Cerebellar Signs:** 
> **DANISH**
> **D** - Dysdiadochokinesia / Dysmetria
> **A** - Ataxia (gait and posture)
> **N** - Nystagmus
> **I** - Intention tremor
> **S** - Slurred speech (Scanning speech)
> **H** - Hypotonia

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
