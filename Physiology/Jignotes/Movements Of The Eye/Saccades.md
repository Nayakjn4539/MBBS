---
status: pending
tags: []
subject: Physiology
topic: Movements Of The Eye
up: 1443
---

# Saccades

**Definition**
*   **Saccades** (or saccadic movements) are rapid, jerky, "jumping" movements of the eyes from one fixation point to another.
*   They are categorized as **ballistic movements**, which means the entire eye movement is preplanned and set into motion to travel a specific distance and then stop abruptly without any mid-course correction.

**Physiological Functions**
*   **Reading:** Saccades allow the eyes to rapidly jump from word to word or line to line across a page.
*   **Visual Scanning:** They are essential for quickly shifting visual focus to successive points of interest in a visual scene (e.g., looking at a series of objects along the road while riding in a moving vehicle).
*   **Visual tracking:** Saccades work in conjunction with smooth pursuit movements to acquire and maintain a visual target on the fovea.

**Neural Control and Integration**
*   **[[Frontal Eye Field]] (Brodmann's area 8):** This cortical area receives inputs from the [[primary motor cortex]] and premotor cortex. It projects downstream to the pontine nuclei (to control eye movements) and to the superior colliculus.
*   **Superior Colliculus:** This midbrain structure plays a major role in integrating and executing saccadic movements.
*   **[[Cerebellum]]:** Because saccades occur so rapidly, it is impossible for the brain to receive peripheral sensory feedback before the movement is completed. Thus, the cerebellum is required to provide a crucial **damping function**. It utilizes learned, subconscious signals to stop the movement precisely at the intended target, thereby preventing overshoot and intention tremor.

> [!warning] Diagram Alert
> Neural pathways illustrating the cortical and subcortical control of saccadic eye movements, including the frontal eye field, superior colliculus, and cerebellum

**Clinical Significance**
*   **Cerebellar Lesions:** Damage to the cerebellum impairs its damping function, leading to **dysmetria** (overshooting or undershooting the target). When the eye overshoots the intended visual target, it must make corrective secondary saccades to finally fixate on the object.
*   Disruption of the saccadic system severely impairs common daily activities like reading and navigating dynamic visual environments.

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
