---
status: pending
tags: []
subject: Physiology
topic: Electroencephalogram And Sleep
up: 1362
---

# Tonic-Clonic Seizures

### Tonic-Clonic Seizures (Grand Mal Seizures)

Tonic-clonic seizures, formerly known as **grand mal seizures**, are the most common type of convulsive generalized seizure. They are characterized by an abrupt loss of consciousness and extreme, widespread neuronal discharges affecting all areas of the brain, including the cerebral cortex, deeper cerebrum, and brain stem. 

#### Pathophysiology and Mechanism
*   **Initiation:** The extreme neuronal overactivity during a tonic-clonic attack is caused by the massive, simultaneous activation of many reverberating neuronal pathways throughout the brain. 
*   **Spinal Cord Involvement:** Discharges are transmitted down the spinal cord, causing generalized seizures that affect the entire body.
*   **Termination:** The factors that terminate the attack involve active inhibition by inhibitory neurons that are activated during the seizure, combined with [[synaptic fatigue]].

#### Clinical Phases of the Seizure
The entire seizure typically lasts from a few seconds up to 3 to 4 minutes. The clinical progression occurs in distinct, sequential phases:

1. **Tonic Phase (Muscle Stiffening)**
   *   **Onset:** Immediate loss of consciousness. If the patient is standing, they will typically fall to the ground.
   *   **Motor Activity:** Characterized by a generalized increase in muscle tone and sustained contraction of the limb muscles. 
   *   **Duration:** This phase generally lasts about 30 seconds.
   *   **Complications:** The individual may bite or "swallow" their tongue. Difficulty breathing often occurs during this rigid phase, frequently leading to [[Cyanosis in newborn|cyanosis]].
2. **Clonic Phase (Convulsive Jerking)**
   *   **Motor Activity:** Following the tonic phase, the patient experiences symmetric, jerky movements of the limbs. This occurs due to rapid, alternating contraction and relaxation of the muscles.
   *   **Duration:** Typically lasts 1 to 2 minutes.
   *   **Autonomic Involvement:** Intense visceral signals frequently lead to the evacuation of the bowel and bladder (uncontrolled urination and defecation).
3. **Postictal Period (Postseizure Depression)**
   *   **Characteristics:** Characterized by severe postseizure depression of the entire [[central nervous system]].
   *   **Recovery:** The patient remains in a stupor for several minutes after the physical attack ceases. Following this, the individual typically experiences profound fatigue and may remain deeply asleep for hours.

> **Mnemonic for Tonic-Clonic Seizure Phases:** 
> * **T**onic = **T**ense (Muscles become rigid and stiff)
> * **C**lonic = **C**onvulsive (Muscles jerk and relax rhythmically)
> * **P**ostictal = **P**ooped (Profound fatigue and stupor)

#### [[Electroencephalogram]] (EEG) Findings
The EEG is a vital diagnostic tool for identifying the generalized nature and distinct phases of a tonic-clonic seizure. Because it is a generalized seizure, the abnormal discharges occur simultaneously on both sides of the brain.

| Seizure Phase | EEG Characteristics | Mechanism/Notes |
| :--- | :--- | :--- |
| **Tonic Phase** | Fast, high-frequency, high-voltage discharges recorded over the entire cortex. | Indicates widespread, highly synchronized neuronal firing. |
| **Clonic Phase** | Slow waves, each preceded by a spike. | The spike-and-slow-wave complexes occur simultaneously with each physical clonic jerk of the muscles. |
| **Postictal Period** | Slow waves persist for a while after the active attack ceases. | Reflects the profound postseizure depression and exhaustion of the cortical neurons. |

> [!warning] Diagram Alert
> Electroencephalogram (EEG) tracing comparing the fast, high-voltage activity of the tonic phase transitioning into the spike-and-slow-wave complexes of the clonic phase in a generalized tonic-clonic seizure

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
