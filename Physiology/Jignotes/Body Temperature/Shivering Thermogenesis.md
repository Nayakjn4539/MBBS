---
status: pending
tags: []
subject: Physiology
topic: Body Temperature
up: 791
---
# Shivering Thermogenesis

**Overview**
Shivering thermogenesis is a primary physiological mechanism for producing heat by increasing muscle activity in response to cold stress. It is an involuntary response of the skeletal muscles aimed at defending and regulating the body's core temperature. The threshold core temperature for shivering to begin is typically around **35.5°C**. 

**Hypothalamic Control**
*   **Primary Motor Center for Shivering:** The control center for this response is located in the dorsomedial portion of the posterior hypothalamus, near the wall of the third ventricle.
*   **Regulation:** 
    *   **Inhibition:** This area is normally kept inhibited by signals from the heat center located in the anterior hypothalamic-preoptic area.
    *   **Excitation:** It is directly excited by cold signals transmitted from [[thermoreceptors]] in the skin and the spinal cord.
*   When the body temperature falls even a fraction of a degree below a critical temperature level, this center is rapidly activated to initiate the shivering response.

**Pathway and Mechanism of Action**
1.  **Signal Transmission:** Once activated, the primary motor center for shivering transmits continuous, nonrhythmic signals.
2.  **Descending Tracts:** These signals travel down through bilateral tracts in the brain stem, pass into the lateral columns of the spinal cord, and finally reach the anterior motor neurons.
3.  **Increased Muscle Tone:** The descending nonrhythmic signals do not directly cause the physical shaking of the muscles. Instead, their primary effect is to increase the overall tone of the skeletal muscles throughout the body by facilitating the excitability of the anterior motor neurons.
4.  **Initiation of Shivering:** Once the background muscle tone rises above a certain critical threshold, the actual physical act of shivering begins. 
5.  **Reflex Oscillation:** The rhythmic shaking movement is believed to result from the feedback oscillation of the muscle spindle stretch reflex mechanism. 

> [!warning] Diagram Alert
> Flowchart illustrating the neural pathway from peripheral cold receptors to the posterior hypothalamus, descending through the brainstem and spinal cord to the anterior motor neurons, culminating in increased muscle tone and feedback oscillation of the muscle spindles

**Physiological Effects**
*   **Heat Production:** Shivering is an incredibly potent mechanism for generating heat. During maximum shivering, body [[Thermal protection of newborn#Heat Production|heat production]] can rise to **four to five times** its normal basal metabolic rate, providing a massive influx of thermal energy to warm the blood and core tissues.
*   **Associated Cold Responses:** Shivering rarely occurs in isolation. It is typically part of a coordinated physiological response to cold that includes [[cutaneous vasoconstriction]] (to decrease heat loss), horripilation (goosebumps), and an increased secretion of [[norepinephrine]] and [[epinephrine]].

**Comparison: Shivering vs. Nonshivering Thermogenesis**
| Feature | Shivering Thermogenesis | [[Nonshivering Thermogenesis]] |
| :--- | :--- | :--- |
| **Primary Effector** | [[Physiological Anatomy of Skeletal Muscle\|Skeletal muscle]] | Brown adipose tissue (BAT) and general cellular metabolism |
| **Mechanism** | Feedback oscillation of the muscle spindle stretch reflex | Uncoupling of [[Oxidative Phosphorylation\|oxidative phosphorylation]]; energy is released as heat instead of forming [[Adenosine Triphosphate\|ATP]] |
| **Primary Mediators** | Somatic motor pathways (anterior motor neurons) | Sympathetic nervous system activation, epinephrine, and norepinephrine |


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
