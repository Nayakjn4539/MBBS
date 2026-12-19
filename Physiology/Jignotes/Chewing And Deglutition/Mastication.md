---
status: pending
tags: []
subject: Physiology
topic: Chewing And Deglutition
up: 674
---


# Mastication (Chewing)

## Overview
Mastication, commonly known as chewing, is the process of breaking down large food particles into smaller ones. While it is mostly a voluntary activity, the process is usually initiated reflexly following the arrival of food in the [[oral cavity]]. 

## Functions of Mastication
* **Physical Breakdown**: Cuts and grinds larger food particles into smaller fragments, preventing damage to the esophageal mucosa during swallowing.
* **Stimulation of Secretion**: Acts as a major stimulus for [[salivary secretion]].
* **Mixing and Lubrication**: Thoroughly mixes food with saliva. The glycoprotein mucin in saliva lubricates the oral contents, helping to form a cohesive food bolus that is easy to swallow.
* **Initiation of Digestion**: Mixes food with the enzymes salivary amylase and lingual lipase, initiating the digestion of carbohydrates and fats even before the food reaches the stomach. By breaking food into smaller particles, it significantly increases the surface area exposed to digestive enzymes.

## Muscles of Mastication
The process relies on the coordinated action of several skeletal muscles to maneuver the jaw and the food:
* **Muscles that close the mouth (Elevate the mandible)**:
  * Masseter
  * Temporalis
  * Medial pterygoid
* **Muscles that open the mouth (Depress the chin)**:
  * Lateral pterygoid
  * Digastric muscle
* **Grinding Movements**: Facilitated by the alternating contractions of the right and left pterygoid muscles. 
* **Accessory Support**: The buccinator muscle helps prevent the accumulation of food between the teeth and cheeks during the chewing process.

## Neural Control and Reflex Pathway
* **Innervation**: Most of the muscles of mastication are innervated by the motor branch of the [[trigeminal nerve]] (the fifth cranial nerve).
* **Brain Stem Centers**: The chewing process is primarily controlled by nuclei located in the brain stem. Stimulation of specific reticular areas within the brain stem taste centers generates rhythmic chewing movements.
* **Higher Cortical Centers**: The process can also be modulated and induced by the stimulation of areas in the Adrenal Gland, [[amygdala]], and the cerebral cortex located near the sensory areas for taste and smell.
* **Reflex Action**: The presence of food in the mouth stimulates oral mechanoreceptors and chemoreceptors. Afferent impulses travel to the brain stem, and efferent impulses are then directed back to the [[Mastication#Muscles of Mastication|muscles of mastication]] to sustain rhythmic chewing.

## Clinical Significance
* **Adequate Chewing**: It is recommended that food be chewed optimally between 20 to 25 times before swallowing. Particles that are too small and lack sufficient saliva fail to form a proper bolus, making swallowing difficult. Conversely, swallowing large, unchewed food particles can provoke strong, often painful contractions in the esophageal musculature. 

> [!warning] Diagram Alert
> flowchart showing the neural reflex arc of mastication, starting from food in the oral cavity triggering sensory receptors, traveling to brain stem taste centers, and sending efferent signals via the trigeminal nerve to the muscles of mastication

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
