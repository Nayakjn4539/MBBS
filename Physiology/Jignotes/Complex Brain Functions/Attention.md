---
status: pending
tags: []
subject: Physiology
topic: Complex Brain Functions
up: 1129
---

# Attention

### Overview of Attention

The central nervous system processes incoming information by actively discarding more than 99% of all sensory input as irrelevant and unimportant. Attention is the highly selective physiological mechanism by which awareness is drawn only to an occasional object or specific stimulus in one's field of vision or surrounding environment. 

### CNS Mechanisms of Attention (The Arousal System)

Attention and arousal are heavily dependent on a network of brainstem, thalamic, and cortical structures that continuously filter and relay sensory data.

*   **[[Reticular Activating System]] (RAS):** The reticular formation in the brainstem houses the RAS, which serves as the primary center of alertness and arousal for the brain. 
*   **Thalamic Relay:** The reticular formation sends ascending projections to the intralaminar complex of the thalamus. 
*   **Cerebral Cortex Activation:** From the intralaminar nuclei of the thalamus, signals are broadly projected to wide areas of the cerebral cortex to maintain a state of wakefulness and attention. 
*   **[[Posterior Parietal Cortex]]:** The right parietal lobe plays a highly specialized role in determining spatial context and actively directing attention to the contralateral (left) side of the body and the environment. 

> [!warning] Diagram Alert
> Cross section of the midline human brain showing the ascending arousal system projecting from the brainstem reticular formation to the intralaminar nuclei of the thalamus and out to the cerebral cortex

When a subject transitions from a relaxed, awake state to an attention-demanding task, the robust activation of these specific ascending arousal pathways can be clearly visualized using positive emission tomography (PET) scans.

### Role of Neurotransmitters

Specific chemical messengers modulate the threshold of the attention and arousal pathways:
*   **[[Catecholamines]]:** Circulating [[epinephrine]] and [[norepinephrine]] act via beta receptors (β-receptors) to stimulate the Reticular Activating System.
*   **Physiological Effect:** This receptor activation generates robust arousal and alerting responses, which can sometimes manifest clinically as anxiety, apprehension, and coarse tremors.

| Brain Region / System | Primary Role in Attention & Arousal |
| :--- | :--- |
| **Reticular Activating System** | Primary center of alertness; initiates ascending arousal signals |
| **Intralaminar complex of the thalamus** | Relays and distributes arousal signals to the entire cerebral cortex |
| **Right parietal lobe** | Determines spatial context; directs attention to the left visual/spatial field |
| **Catecholamines** | Chemical modulators that heighten RAS activity via β-receptors |

### Disorders of Attention and Arousal

#### Neglect Syndrome (Personal Neglect Syndrome)
Neglect syndrome is a profound deficit in spatial attention and awareness, rather than a primary visual or motor deficit.
*   **Etiology:** Caused by localized lesions or severe damage to the right posterior parietal cortex (a key part of the right parietal lobe).
*   **Clinical Presentation:** The patient seems completely unaware of the left side of their body, as well as persons, objects, and events occurring on their left. 
*   **Behavioral Signs:** Patients may avoid using their left arm or left hand for tasks, fail to wash the left side of their body, and act as though the left half of their body does not exist.
*   **Diagnostic Testing:** When asked to copy a simple drawing (e.g., a clock or a flower), the patient's ability to draw the left side of the object is severely impaired or completely omitted.

> [!warning] Diagram Alert
> Illustration of a patient's drawing in neglect syndrome showing severe impairment and omission of the left side of the copied object

> **Mnemonic for Neglect Syndrome Laterality:**
> **R**ight **P**arietal **L**esion makes the patient **R**eally **P**oor at **L**ooking **L**eft. 

#### Lesions of the Reticular Activating System
Because the RAS dictates the baseline level of cortical alertness, extensive damage to this brainstem area directly abolishes both attention and consciousness, leading to [[coma]] or persistent unconsciousness.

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
