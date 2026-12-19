---
status: pending
tags: []
subject: Obstetrics
topic: Physiological Changes During Pregnancy
up: 40
---

# Nervous System changes during Pregnancy

### Central Nervous System (CNS) Changes

Changes in the [[central nervous system]] during pregnancy are relatively few and primarily subtle. While gross anatomical changes do not occur, functional and cognitive alterations are frequently observed:

*   **Cognitive Alterations:** Pregnant women commonly report issues with [[attention]], concentration, and memory throughout pregnancy and the early puerperium.
*   **Memory Decline:** Systematic studies have documented a pregnancy-related memory decline, which is typically limited to the third trimester. This decline is independent of depression, anxiety, or sleep deprivation. 
*   **Reversibility:** These cognitive changes are entirely transient and resolve quickly following [[Pregnancy and Delivery#Delivery|delivery]].
*   **Objective Testing:** On formal psychological testing, pregnant women in late pregnancy perform significantly worse on tests of verbal recall and processing speed when compared to matched nonpregnant controls.
*   **Magnesium Sulfate Effect:** Interestingly, women suffering from [[preeclampsia]] who receive [[magnesium sulfate]] demonstrate improved attention and memory when compared with normal pregnant women.

> [!warning] Diagram Alert
> flowchart showing the progression of third-trimester cognitive changes from fluid retention and hormonal shifts to memory decline and postpartum resolution

### Peripheral Nervous System (PNS) Changes

Peripheral neuropathies in pregnancy are primarily mechanical, resulting from fluid retention, [[edema]], and anatomical shifts that compress peripheral nerves. 

*   **[[Carpal Tunnel Syndrome]]:** This is the most common neuropathy in pregnancy. It results from the compression of the median nerve underneath the flexor retinaculum over the wrist joint. It typically manifests in the later months of pregnancy and presents as pain, numbness, and paresthesia in the hands and arm. 
*   **Lateral Cutaneous Nerve Compression:** Compression of the lateral cutaneous nerve of the thigh beneath the inguinal ligament leads to paresthesia and sensory loss over the anterolateral aspect of the thigh. 
*   **Obstetrical Neuropathies:** As the fetal head descends into the [[maternal pelvis]], pressure on the branches of the lumbosacral nerve plexus can occur. This manifests as intense neuralgia or cramp-like pain extending down one or both legs.

### Intrapartum and Postpartum Nerve Vulnerabilities

During labor and the immediate postpartum period, specific nerves are highly vulnerable to injury due to fetal descent or maternal positioning:
*   **Lumbosacral Plexus Injury:** Components of the lumbosacral plexus crossing the pelvic brim can be physically compressed by the fetal head or by obstetric forceps during an operative vaginal delivery.
*   **Common Fibular Nerve (Peroneal Nerve) Injury:** This nerve can be externally compressed when the maternal legs are positioned in stirrups, especially during a prolonged second-stage labor.
*   If major nerves are injured during delivery, the pain may continue postpartum, accompanied by variable degrees of sensory loss, muscle paralysis, or footdrop.

### Summary Table of Nervous System Changes

| **Neurological Aspect** | **Key Clinical Presentation** | **Timing / Resolution** |
| :--- | :--- | :--- |
| **Cognitive Function** | Decreased memory, verbal recall, and processing speed. | Peaks in the third trimester; resolves postpartum. |
| **Median Nerve** | Carpal tunnel syndrome (pain/tingling in hands). | Later months of pregnancy; usually resolves postpartum. |
| **Lateral Cutaneous Nerve of the Thigh** | Sensory loss and paresthesia on the anterolateral thigh. | Later months of pregnancy. |
| **Lumbosacral Nerve Plexus** | Neuralgia or radiating leg pain. | Intrapartum (during fetal descent). |
| **Common Fibular Nerve** | Potential footdrop or motor paralysis. | Intrapartum (prolonged stirrup use). |

> **Mnemonic for Nervous System Changes in Pregnancy:**
> **C**ognitive **M**emory **L**apses **C**ause **F**rustration
> *   **C**ognitive decline (3rd trimester)
> *   **M**edian nerve compression (Carpal Tunnel)
> *   **L**ateral cutaneous nerve of thigh compression
> *   **C**ommon **F**ibular nerve compression (Stirrups)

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
