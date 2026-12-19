---
status: pending
tags: []
subject: Physiology
topic: Sensation Of Pain, Itch And Temperature
up: 1177
---

# Hyperalgesia

### Definition and Core Concept
Hyperalgesia is defined as an increased sensitivity and lowered threshold to painful stimuli, resulting in an exaggerated response to a noxious (painful) stimulus. It occurs when a pain nervous pathway becomes excessively excitable. 

### Classification of Hyperalgesia
Hyperalgesia is broadly categorized into two major types based on the underlying pathophysiological mechanisms:

#### 1. Primary Hyperalgesia
*   **Mechanism:** Caused by the excessive sensitivity of the [[nociceptors]] (pain receptors) themselves.
*   **Etiology:** Usually occurs due to local tissue damage and [[inflammation]] of the skin. 
*   **Classic Example:** The extreme sensitivity of sunburned skin, which results from the sensitization of skin pain endings by local tissue products (e.g., [[histamine]], [[prostaglandins]]) released from the burn.

#### 2. Secondary Hyperalgesia
*   **Mechanism:** Caused by the facilitation of sensory transmission within the [[central nervous system]].
*   **Etiology:** Frequently results from lesions in the spinal cord or the [[thalamus]] rather than peripheral receptor sensitization.

### Pathophysiology of Sensitization (Chemical Mediators)
Tissue injury releases multiple chemical mediators that either directly activate or sensitize nociceptors, leading to Hyperalgesia and Allodynia:
*   **Sensitizers:** [[Bradykinin]] and prostaglandins sensitize or activate nociceptors.
*   **Neuropeptide Release:** Activated nociceptors release Substance P and Calcitonin gene-related peptide (CGRP). 
    *   Substance P acts on mast cells to cause degranulation, releasing histamine which further activates nociceptors. It also causes plasma extravasation.
    *   Calcitonin gene-related peptide dilates blood vessels.
    *   The resulting [[edema]] causes additional release of bradykinin.
*   **Platelet Activation:** [[Serotonin]] (5-HT) is released from platelets and further activates nociceptors.

> **Mnemonic:** 
> To remember the chemical mediators causing pain sensitization, remember: **"Pain Hurts Badly Sometimes"**
> **P** = Prostaglandins
> **H** = Histamine
> **B** = Bradykinin
> **S** = Serotonin

> [!warning] Diagram Alert
> chemical mediators releasing at the site of injury sensitizing nociceptors leading to hyperalgesia and allodynia

### Clinical Associations
*   **Inflammatory Pain:** Mediators of inflammation lower the threshold for pain in the injured area, meaning a minor painful stimulus elicits severe pain.
*   **Neuropathic Pain:** Nerve injury (e.g., diabetic neuropathy, neuralgia, root irritation from disk prolapse) is frequently associated with Hyperalgesia, Allodynia, and increased cutaneous sensitivity.
*   **[[Visceral Pain]]:** When a visceral organ is inflamed or hyperemic, relatively minor stimuli can cause severe pain, presenting as a form of visceral hyperalgesia.

### Differential Terminology in Sensory Abnormalities
To properly assess sensory deficits or hypersensitivities, it is critical to differentiate Hyperalgesia from related pain perception terms:

| Term | Definition / Characteristic Feature | Example / Note |
| :--- | :--- | :--- |
| **Hyperalgesia** | Exaggerated response to a noxious stimulus; lowered pain threshold. | A minor pinprick causes excruciating pain. |
| **Allodynia** | Sensation of pain in response to a normally innocuous (non-painful) stimulus. | A warm shower on sunburned skin causing sharp pain or pain from light touch. |
| **Hyperpathia** | Defect in pain perception associated with an exaggerated reaction to a stimulus once it is perceived. | Increased reaction to painful stimuli as well as to other non-painful stimuli. |
| **Hypoalgesia** | Decreased sensitivity and raised threshold to painful stimuli. | Less pain felt than normally expected from a noxious stimulus. |
| **[[Analgesia]]** | Complete loss of pain sensation. | May not be associated with the loss of other tactile sensations. |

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
