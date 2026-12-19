---
status: pending
tags: []
subject: Anatomy
topic: Neuroanatomy
up: 1009
---
# Reticular Formation

The **reticular formation** consists of a deeply placed, continuous network of interconnected nerve cells and nerve fibers (resembling a net). It extends through the central axis of the central nervous system, from the [[Spinal cord]] up through the [[Medulla oblongata]], pons, midbrain, subthalamus, hypothalamus, and the [[Thalamus]]. It is strategically placed among important nerve tracts and nuclei to receive and modulate a vast amount of sensory and motor information.

> [!warning] Diagram Alert
> anatomical location and three longitudinal columns of the reticular formation in the brainstem

#### Anatomical Organization (Longitudinal Columns)
The diffuse network of the reticular formation is traditionally divided into three distinct longitudinal columns extending through the brainstem.

| Column Name | Neuronal Size | Anatomical Features |
| :--- | :--- | :--- |
| **Median Column** | Intermediate-size neurons | Occupies the median plane. Corresponds to the *raphe nuclei*, which are major sites of serotonin production. |
| **Medial Column** | Large (gigantocellular) neurons | Contains the main efferent (motor) pathways of the reticular formation. |
| **Lateral Column** | Mainly small (parvocellular) neurons | Serves primarily as the sensory (afferent) receptive area of the reticular formation. |

#### Major Nervous Connections
The reticular formation relies on its exceptionally long dendrites to receive input from widely placed ascending and descending pathways, allowing it to integrate information from across the entire nervous system.

**Afferent (Incoming) Projections**
*   **From the spinal cord:** Spinoreticular tracts, spinothalamic tracts, and the [[medial lemniscus]].
*   **From cranial nerve nuclei:** Ascending pathways including vestibular, acoustic, and visual tracts.
*   **From the cerebellum:** Cerebelloreticular pathway.
*   **From higher centers:** Primary motor cortex, somesthetic cortex, corpus striatum, and the limbic system.

**Efferent (Outgoing) Projections**
*   **To the spinal cord and brainstem:** Reticulospinal and reticulobulbar tracts (influencing anterior horn cells and cranial nerve motor nuclei).
*   **To the autonomic nervous system:** Descending pathways controlling sympathetic and parasympathetic outflows.
*   **To higher centers:** Projections to the corpus striatum, cerebellum, red nucleus, substantia nigra, tectum, and the [[Hypothalamus]]. 
*   **To the cerebral cortex:** Fibers relaying through the intralaminar, midline, and reticular nuclei of the thalamus project to widespread areas of the cerebral cortex.

---

#### Functions of the Reticular Formation

To easily remember the diverse and critical functions of the reticular formation, use the mnemonic **SCREAM**:
*   **S**leep and biological rhythms
*   **C**onsciousness and arousal
*   **R**eflexes and muscle tone
*   **E**ndocrine nervous system control
*   **A**utonomic regulation
*   **M**odulation of pain

**1. Sleep and Biological Rhythms**
Through its extensive connections with the hypothalamus, the reticular formation significantly influences the body's biological clocks and circadian rhythms.

**2. Consciousness and Arousal (The ARAS)**
The Ascending reticular activating system (ARAS) is a critical functional component of the reticular formation. Multiple ascending pathways project to different parts of the cerebral cortex to arouse and awaken it. The ARAS is responsible for maintaining the state of wakefulness and varying the level of consciousness.

**3. Reflexes and Muscle Tone**
Through the *reticulospinal* and *reticulobulbar tracts*, the reticular formation modulates the activity of alpha and gamma motor neurons. It can facilitate or inhibit voluntary movements, regulate reciprocal inhibition during prime mover contraction, and maintain the tone of antigravity muscles for posture.

**4. Endocrine Nervous System Control**
By directly or indirectly influencing the hypothalamic nuclei, the reticular formation helps regulate the release of both releasing and release-inhibiting hormones, thereby controlling the anterior pituitary gland.

**5. Autonomic Regulation**
Certain reticular nuclei act as vital centers (e.g., cardiovascular and respiratory centers in the medulla). By influencing higher autonomic centers in the hypothalamus and lower autonomic outflows in the brainstem and spinal cord, it controls functions like heart rate, blood pressure, and respiration.

**6. Modulation of Pain (Somatic and Visceral Sensation)**
The reticular formation acts as a gateway for sensory information. Because all ascending pathways send collateral fibers into the reticular formation, it can filter or modulate incoming pain and sensory signals before they reach the level of conscious perception.

---

#### Clinical Anatomy

**Lesions of the Reticular Formation**
Because the ARAS is strictly required for the maintenance of consciousness, pathological lesions (such as tumors, hemorrhages, or severe trauma) involving the reticular formation in the brainstem or upper diencephalon can result in a persistent loss of consciousness or deep coma. 

**Epilepsy and the Reticular Formation**
It has been suggested that the sudden loss of consciousness characterizing certain forms of epileptic seizures (e.g., generalized tonic-clonic seizures) may be due to the sudden widespread inhibition of the reticular formation within the upper diencephalon. 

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
