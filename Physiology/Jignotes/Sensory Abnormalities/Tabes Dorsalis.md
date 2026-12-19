---
status: pending
tags: []
subject: Physiology
topic: Sensory Abnormalities
up: 1213
---
# Tabes Dorsalis

### **Definition and Etiology**
Tabes dorsalis (also known as tabetic syndrome) is a progressive neurologic manifestation of [[Syphilis|tertiary syphilis]], a late-stage infection caused by the spirochete *[[Treponema pallidum]]*. It is characterized by the slow, progressive demyelination and degeneration of the dorsal roots and the dorsal columns of the spinal cord.

### **Pathophysiology**
The primary lesion in tabes dorsalis involves the posterior structures of the spinal cord.
*   **Dorsal Columns**: Degeneration disrupts the [[Dorsal Column-Medial Lemniscal System|Dorsal Coloumn Medial Lemniscus]] pathway, leading to a profound loss of proprioception, vibration sense, and discriminative touch.
*   **Dorsal Roots**: Damage to the sensory nerve fibers entering the spinal cord impairs incoming sensory signals and disrupts the afferent limb of the [[reflex arc]].
*   **Autonomic Neuropathy**: Tabes dorsalis frequently causes degeneration of autonomic pathways, leading to severe autonomic dysfunction (e.g., loss of bladder control, orthostatic hypotension).

> [!warning] Diagram Alert
> cross section of spinal cord showing bilateral demyelination and degeneration in the dorsal columns and dorsal roots

### **Clinical Manifestations**
The sensory and autonomic denervation leads to a classic triad of neurological symptoms, alongside notable ocular signs.

#### **1. Sensory and Motor Abnormalities**
| Feature | Description | Pathophysiological Basis |
| :--- | :--- | :--- |
| **Sensory Ataxia** | Clumsy, uncoordinated, and wide-based gait. Patients often stomp their feet to generate stronger sensory feedback. | Loss of conscious proprioception conveyed by the [[fasciculus gracilis]] and [[fasciculus cuneatus]]. |
| **Romberg Sign** | Severe swaying or falling when the patient stands with feet together and eyes closed. | Loss of visual compensation for the underlying proprioceptive deficit. |
| **Lightning Pains** | Sudden, severe, stabbing, and excruciating bursts of pain, typically in the abdomen and legs. | Irritation and abnormal firing of damaged nociceptive fibers in the dorsal roots. |
| **Areflexia** | Loss of deep tendon reflexes (e.g., knee jerk, ankle jerk). | Destruction of the Ia afferent fibers that form the sensory limb of the stretch reflex arc. |
| **Paresthesia** | Numbness, tingling, or "pins and needles" sensations in the extremities. | Peripheral sensory neuropathy. |

#### **2. Ocular Abnormalities: [[Argyll Robertson Pupil]]**
A hallmark finding in tertiary syphilis and tabes dorsalis is the Argyll Robertson pupil (often colloquially referred to as the "prostitute's pupil").
*   **Sign:** The pupil fails to respond to light (absent [[pupillary light reflex]]) but successfully constricts during near vision (intact [[accommodation reflex]]).
*   **Mechanism:** Caused by localized damage to the pretectal area or olivary pretectal nucleus in the midbrain. This lesion interrupts the fibers projecting to the Edinger-Westphal nucleus for the light reflex, while sparing the distinct cortical pathways that mediate lens accommodation and pupillary constriction for near vision.

#### **3. Autonomic Neuropathy**
*   **Neurogenic Bladder**: Patients develop a flaccid, overdistended bladder with overflow incontinence due to loss of sensory feedback indicating bladder fullness.
*   **Vasomotor Dysfunction**: May result in [[postural hypotension]] or orthostatic hypotension because of impaired sympathetic reflex arcs. 

### **Mnemonic for Tabes Dorsalis**
To easily remember the hallmark clinical features, use the mnemonic **TABES**:
*   **T** - **Tremor** / **Tendon reflexes** absent (Areflexia)
*   **A** - **Argyll Robertson pupil** (accommodates, but doesn't react to light)
*   **B** - **Bladder dysfunction** / **Bowel dysfunction** (autonomic neuropathy)
*   **E** - **Excruciating lightning pains**
*   **S** - **Sensory ataxia** / **Syphilis** (Tertiary) / **Spinal cord** dorsal columns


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
