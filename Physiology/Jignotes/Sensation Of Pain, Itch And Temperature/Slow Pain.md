---
status: pending
tags: []
subject: Physiology
topic: Sensation Of Pain, Itch And Temperature
up: 1172
---

# Slow Pain

### Characteristics of Slow Pain

**Slow pain** (also referred to as **[[Anaesthesia and Pain Relief#Chronic Pain|chronic pain]]**, **slow burning pain**, **aching pain**, **throbbing pain**, or **nauseous pain**) is a type of pain typically associated with ongoing tissue destruction or inflammation. It plays a critical protective role by forcing the individual to rest and protect the injured area, thereby promoting healing.

*   **Onset and Duration:** It begins after a delay of 1 second or more following the application of a painful stimulus. The intensity then increases slowly over many seconds to minutes. 
*   **Quality:** Usually described as dull, aching, or throbbing. It can lead to prolonged, almost unbearable suffering.
*   **Location:** Can occur both in the skin and in almost any deep tissue or visceral organ.

### Stimuli and Receptors

Slow pain is elicited by various noxious stimuli, but the most prominent triggers are chemical mediators released during tissue damage, tissue ischemia, or muscle spasm. 

*   **Primary Stimuli:** Elicited predominantly by **chemical stimuli**, though persistent mechanical or thermal stimuli can also trigger it.
*   **Direct Excitants:** Chemicals that directly excite the [[free nerve endings]] include [[bradykinin]], [[serotonin]], [[histamine]], potassium ions, acids, [[acetylcholine]], and proteolytic enzymes.
    *   *Note:* Bradykinin is often considered the agent most responsible for causing pain following tissue damage.
*   **Sensitizers:** [[Prostaglandins]] and Substance P do not directly excite the nerve endings but strongly enhance their sensitivity to other pain-inducing chemicals.

> **Mnemonic for Chemical Pain Stimuli:**
> **BASH KAP** 
> **B**radykinin, **A**cids, **S**erotonin, **H**istamine, **K**+ (Potassium), **A**cetylcholine, **P**roteolytic enzymes.

### Neural Pathway for Slow Pain

Slow pain transmission utilizes a highly specific and ancient multineuron system known as the **paleospinothalamic tract**.

#### 1. First-Order Neurons (Peripheral Fibers)
*   **Fibers:** Transmitted to the spinal cord via **Sensation Of Pain, Itch And Temperature**.
*   **Properties:** These are unmyelinated, fine fibers with a small diameter (0.4 to 1.2 µm) and a slow conduction velocity of **0.5 to 2 m/s**.
*   **Neurotransmitters Released:** The C fiber terminals release both **glutamate** and **Substance P**. 
    *   *Glutamate* acts instantaneously (lasting only milliseconds).
    *   *Substance P* is released much more slowly, building up in concentration over seconds to minutes, which accounts for the lagging, progressively increasing sensation of slow pain.

#### 2. Second-Order Neurons (Spinal Cord)
*   **Termination:** C fibers enter the spinal cord via the dorsal roots and terminate almost entirely in **lamina II** and **lamina III** of the dorsal horns. Together, these laminae are known as the **[[substantia gelatinosa]]**.
*   **Relay:** Most signals then pass through one or more short-fiber interneurons within the dorsal horns before projecting to **lamina V**.
*   **Decussation:** From lamina V, the last neurons in this series give rise to long axons that cross to the opposite side of the cord through the **[[anterior commissure]]**.
*   **Ascending Tract:** The fibers then ascend to the brain via the **anterolateral pathway**, specifically traveling in the **paleospinothalamic tract**.

#### 3. Brainstem and Thalamic Projections
The paleospinothalamic pathway is characterized by diffuse and widespread terminations, which explains the systemic and emotional effects of slow pain.

*   **Brainstem Termination:** 75% to 90% of the fibers terminate in the lower brain regions before reaching the thalamus. Major termination sites include:
    *   The **reticular nuclei** of the medulla, pons, and mesencephalon.
    *   The **tectal area** of the mesencephalon (deep to the colliculi).
    *   The **periaqueductal gray region** surrounding the aqueduct of Sylvius.
*   **Thalamic Relay:** Only 10% to 25% of the fibers pass all the way to the thalamus, terminating in the **intralaminar nuclei** and the **ventrolateral nuclei**.
*   **Higher Cortical Projections:** From the brainstem and thalamus, multiple short-fiber neurons relay the signals upward into the Adrenal Gland, the [[limbic system]], and the somatosensory cortex.

> [!warning] Diagram Alert
> Pathway of the Paleospinothalamic tract showing C-fibers entering the substantia gelatinosa, crossing the anterior commissure, ascending via the anterolateral column, and terminating diffusely in the brainstem reticular formation and intralaminar thalamic nuclei

### Systemic Effects and Perception

Because of its unique, diffuse anatomical projections, slow pain produces profound systemic, emotional, and autonomic effects:

*   **Poor Localization:** Because the paleospinothalamic fibers project diffusely and have extensive branching, slow pain is poorly localized compared to fast pain. It is often felt as a generalized ache over a broad area.
*   **Arousal and Wakefulness:** The extensive projections to the [[reticular activating system]] (RAS) in the brainstem have a strong arousal effect on nervous activity throughout the entire brain. This explains why it is almost impossible for a patient to sleep when experiencing severe chronic pain.
*   **Emotional/Motivational Response:** Connections to the limbic system evoke the affective components of pain, resulting in feelings of suffering, unpleasantness, and behavioral avoidance.
*   **Autonomic Responses:** Projections to the hypothalamus mediate autonomic changes often associated with slow, visceral pain, such as nausea, [[Sweating Mechanism|sweating]], changes in blood pressure, and decreased heart rate.

### Comparison: Fast Pain vs. Slow Pain

| Feature | Fast Pain | Slow Pain |
| :--- | :--- | :--- |
| **Synonyms** | Sharp, pricking, acute, electric | Dull, aching, burning, throbbing, chronic |
| **Onset** | < 0.1 seconds | > 1 second, gradually increases |
| **Fiber Type** | A-delta fibers (Myelinated) | C fibers (Unmyelinated) |
| **Conduction Velocity** | 6 - 30 m/s | 0.5 - 2 m/s |
| **Neurotransmitter** | Glutamate | Substance P and Glutamate |
| **Spinal Termination** | Lamina I (Lamina marginalis) | Laminae II & III (Substantia gelatinosa) -> Lamina V |
| **Ascending Tract** | Neospinothalamic tract | Paleospinothalamic tract |
| **Localization** | Highly precise | Poor, diffuse |
| **Associated Stimuli** | Mechanical, thermal | Mainly chemical (also persistent mechanical/thermal) |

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
