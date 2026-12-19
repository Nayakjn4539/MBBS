---
status: pending
tags: []
subject: Anatomy
topic: Neuroanatomy
up: 1005
---
# Basilar Artery

### Formation and Course
The basilar artery is a large, midline blood vessel formed by the convergence of the right and left vertebral arteries at the lower border of the [[pons]], corresponding to the medullopontine junction. 

As it ascends, it lies situated within the pontine cistern of the subarachnoid space. The artery courses upwards along the ventral surface of the pons, comfortably resting within the shallow median groove known as the basilar sulcus.

### Termination
The basilar artery terminates at the upper border of the pons, typically within the interpeduncular cistern lying posterior to the dorsum sellae. It ends by bifurcating into two terminal branches: the right and left posterior cerebral arteries.

> [!warning] Diagram Alert
> ventral view of the brainstem showing the formation, course, and branches of the basilar artery

### Branches of the Basilar Artery
The basilar artery gives off multiple critical branches along its ascent before terminating. These are summarized below:

| Branch Name | Type / Quantity | Anatomical Notes and Distribution |
| :--- | :--- | :--- |
| **Pontine branches** | Numerous, small | Come off at right angles from either side of the basilar artery to directly supply the pontine tissue. |
| **Labyrinthine artery** | Paired | Slender branch that accompanies the facial (VII) and vestibulocochlear (VIII) cranial nerves to supply the internal ear. |
| **Anterior inferior cerebellar artery (AICA)** | Paired | Supplies the anterior and inferior portions of the cerebellum. |
| **Superior cerebellar artery** | Paired | Arises just proximal to the terminal bifurcation; supplies the superior surface of the cerebellum. |
| **Posterior cerebral artery (PCA)** | Paired (Terminal) | Forms the terminal bifurcation of the basilar artery, supplying the visual cortex of the occipital lobe and taking part in the formation of the [[Circle of Willis]]. |

**Mnemonic to Remember the Branches:**
***"P***lease ***L***et ***A***natomy ***S***tudents ***P***ass!"
*   ***P***ontine branches
*   ***L***abyrinthine artery
*   ***A***nterior inferior cerebellar artery (AICA)
*   ***S***uperior cerebellar artery
*   ***P***osterior cerebral artery (PCA)

### Clinical Anatomy
*   **Basilar Artery Thrombosis or Hemorrhage:** Occlusion or bleeding of the basilar artery or its pontine branches restricts blood supply to the brainstem. A severe pontine hemorrhage is often fatal and presents clinically with bilateral paralysis of the face and limbs (quadriplegia), pinpoint pupils (due to sympathetic ocular fiber damage), and hyperpyrexia (loss of hypothalamic temperature regulation).
*   **AICA Syndrome:** Blockage of the anterior inferior cerebellar artery leads to Lateral Pontine Syndrome, which affects multiple cranial nerves (specifically the facial and vestibulocochlear nerves) leading to ipsilateral facial paralysis, hearing loss, and loss of pain and temperature sensation on the face. 
*   **Aneurysms:** The basilar artery, particularly at its bifurcation into the posterior cerebral arteries, is a common site for cerebral aneurysms in the posterior circulation.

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
