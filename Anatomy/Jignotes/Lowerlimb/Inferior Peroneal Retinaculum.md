---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb
up: 785
---

# Inferior Peroneal Retinaculum

**Definition and Location**
* The inferior peroneal retinaculum (also referred to as the inferior fibular retinaculum) is a specialized, localized band-shaped thickening of the deep fascia of the lower limb.
* It is situated on the lateral aspect of the ankle, specifically just below the lateral malleolus.
* It works in conjunction with the superior peroneal retinaculum, which is located just above the lateral malleolus.

**Primary Function**
* The main physiological role of the inferior peroneal retinaculum, like other retinacula around the ankle joint, is to tightly bind down the underlying tendons.
* By doing so, it serves to prevent the bowstringing of these tendons during muscle contraction and preserves mechanical efficiency during the diverse movements of the ankle and foot joints.

**Contents and Anatomical Relations**
* The retinaculum bridges over and protects the tendons of the [[peroneus longus]] and [[peroneus brevis]] muscles as they descend from the lateral compartment of the leg towards their insertion points in the foot.
* *Please note: The specific anatomical attachments of this retinaculum (such as its blending with the stem of the inferior extensor retinaculum and its exact insertion on the lateral calcaneal surface) include information from outside of the given sources, and you may want to independently verify that information.*
* A distinct bony prominence known as the peroneal trochlea is frequently present on the lateral surface of the [[calcaneus]], located approximately a finger-breadth below the lateral malleolus.
* The inferior peroneal retinaculum spans across this region, effectively segregating the two tendons: the tendon of the peroneus brevis passes *above* the peroneal trochlea, whereas the tendon of the peroneus longus passes *below* it.

**Summary of the Peroneal Retinacula**

| Feature | Superior Peroneal Retinaculum | Inferior Peroneal Retinaculum |
| :--- | :--- | :--- |
| **Position** | Situated just above the lateral malleolus | Situated just below the lateral malleolus |
| **Contained Structures** | Tendons of the peroneus longus and brevis | Tendons of the peroneus longus and brevis |
| **Biomechanical Role** | Retains tendons in place during joint movement | Prevents bowstringing of tendons during contraction |
| **Relationship to Peroneal Trochlea** | Lies proximal to the trochlea | Overlies the trochlea, separating the two tendons |

**Mnemonic**
To remember the spatial relationship of the peroneal tendons as they pass under the inferior peroneal retinaculum at the peroneal trochlea, use this simple phrase:
***"Brevis Bounces Above, Longus Lounges Below"***
*   Peroneus **B**revis passes **above** the peroneal trochlea.
*   Peroneus **L**ongus passes **below** the peroneal trochlea.

> [!warning] Diagram Alert
> lateral view of the ankle illustrating the superior and inferior peroneal retinacula the peroneal trochlea and the passage of the peroneus longus and brevis tendons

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
