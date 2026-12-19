---
status: pending
tags: []
subject: Physiology
topic: Functional Anatomy And Functions Of The Ear
up: 1454
---

# Tympanic Reflex

### Tympanic Reflex (Attenuation Reflex)

The Tympanic reflex, also known as the Acoustic reflex or **Attenuation reflex**, is an involuntary, protective neural mechanism designed to decrease the transmission of loud sounds through the [[middle ear]] to the [[inner ear]]. 

#### Effector Muscles
The reflex is mediated by the contraction of two small skeletal muscles located within the middle ear:

| Muscle | Attachment | Cranial Nerve Innervation | Primary Action |
| :--- | :--- | :--- | :--- |
| **Tensor tympani muscle** | Manubrium of the malleus | [[Trigeminal nerve]] (CN V) | Pulls the malleus medially, increasing tension on the [[tympanic membrane]]. |
| **Stapedius muscle** | Neck of the stapes | [[Facial nerve]] (CN VII) | Pulls the footplate of the stapes laterally, pulling it out of the oval window. |

*Mnemonic to remember nerve supply:* **"Two T's and S-S"** 
*   **T**ensor **T**ympani is innervated by the **T**rigeminal nerve. 
*   **S**tapedius is innervated by the **S**eventh nerve (Facial).

> [!warning] Diagram Alert
> Flowchart demonstrating the pathway of the tympanic reflex, from the arrival of a loud sound wave to the bilateral contraction of the middle ear muscles and the resulting tightening of the ossicular chain

#### Mechanism of Action
1. **Stimulus Detection:** The reflex is initiated by a prolonged, loud noise.
2. **Muscle Contraction:** The tensor tympani muscle and stapedius muscle contract reflexively and simultaneously in both ears.
3. **Rigidity of the Ossicular Chain:** These muscles exert opposing forces. The tensor tympani muscle pulls the malleus inward, while the stapedius muscle pulls the stapes outward. 
4. **Attenuation:** This opposing tension forces the ossicular chain closer together, making the articulation sites highly rigid. 
5. **Decreased Vibration:** The overall vibration transmitted through the ossicles to the inner ear is drastically reduced, decreasing the degree of stimulation on the hair cells present in the [[cochlea]].

#### Latency and Limitations
*   **Reaction Time:** The activation time for the tympanic reflex is **40 to 160 milliseconds**. 
*   **Limitation:** Because of this built-in latency, the reflex *cannot* protect the inner ear from sudden, abrupt, and explosive loud sounds (e.g., a gunshot or a bomb blast) because the acoustic trauma reaches the cochlea before the reflex can be fully activated.

#### Functions and Significance
*   **Protection of the Cochlea:** It prevents damage to the delicate sensory hair cells of the inner ear from sustained loud environmental noises.
*   **Masking Low-Frequency Sounds:** The reflex preferentially decreases the transmission of low-frequency sounds. This helps in masking loud background low-frequency noises, allowing a person to focus on high-frequency sounds (such as human speech) in a noisy environment.
*   **Decreasing Sensitivity to One's Own Voice:** The reflex is activated by collateral nerve signals sent from the brain at the exact same time the brain activates the voice mechanism. This prevents a person's own speech from overstimulating their auditory receptors.

#### Clinical Significance
*   **Hyperacusis:** If the facial nerve is damaged (e.g., in Bell's palsy), it can lead to paralysis of the stapedius muscle. Without the dampening effect of the stapedius muscle, normal sounds are perceived as painfully loud, a condition known as hyperacusis.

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
