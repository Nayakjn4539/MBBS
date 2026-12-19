---
status: pending
tags: []
subject: Physiology
topic: Sensation Of Pain, Itch And Temperature
up: 1176
---

# Referred Pain

Referred pain is defined as the phenomenon where pain originating in one part of the body, particularly from a visceral organ, is perceived in a distant somatic structure or surface area of the body. Because highly localized damage to the viscera seldom causes severe pain, and internal ailments often lack other clinical signs, understanding the common patterns of referred pain is an essential diagnostic tool in clinical medicine.

## Mechanisms and Theories of Referred Pain

> [!warning] Diagram Alert
> schematic showing the convergence projection theory of referred pain illustrating somatic and visceral primary afferent fibers converging onto a single second order neuron in the dorsal horn of the spinal cord

Several theories have been established to explain the exact neurological pathophysiology of referred pain:

### 1. Dermatomal Theory
When [[visceral pain]] is referred to the surface of the body, it is generally localized to the specific dermatomal segment from which the visceral organ originated during embryonic development, rather than its current anatomical location. Because the cerebral cortex lacks firsthand experience that different internal organs exist, it relies heavily on this embryological neural mapping.

### 2. Convergence Theory (Convergence-Projection Theory)
This is the most widely accepted mechanism explaining the referral of pain.
* Somatic afferent fibers and visceral afferent fibers converge and synapse on the exact same [[Gustatory Afferent Pathways#Second-Order Neurons|second-order neurons]] within the dorsal horn of the spinal cord.
* These second-order neurons travel via the spinothalamic tract to the [[thalamus]] and ultimately project to the somatosensory cortex.
* Since the total number of second-order neurons is less than the number of [[Gustatory Afferent Pathways#First-Order Neurons|first-order neurons]] (afferent fibers), the brain cannot differentiate whether the original signal came from the viscera or the somatic area. Thus, the brain projects the sensation to the more commonly stimulated somatic structures.

### 3. Facilitation Theory
Prolonged and intense stimulation of visceral pain fibers can facilitate or sensitize the activity of the endings of somatic pain fibers entering the spinal cord. Consequently, minor somatic stimuli are amplified and reach the threshold for perception, leading the brain to perceive pain in the corresponding somatic region.

### 4. Experience Theory
This theory suggests that because the brain is accustomed to continually receiving pain signals from the skin and external structures rather than from internal organs, it defaults to interpreting incoming visceral pain signals as originating from the corresponding skin area based on past physiological experience.

## Common Clinical Examples of Referred Pain

Tracing the embryological origin of organs allows clinicians to predict where a patient will report pain. 

| Visceral Organ | Embryological Segment | Common Site of Referred Pain | Clinical Condition |
| :--- | :--- | :--- | :--- |
| **[[Heart]]** | C3 to T5 | Inner aspect of the left arm, side of the neck, over the shoulder, pectoral muscles, and substernal area of the upper chest. | **Myocardial Infarction**, **[[Angina Pectoris]]** |
| **[[Bilirubin Metabolism\|Gallbladder]]** | C3 to C5 (via phrenic nerve) | Tip of the right shoulder. | **[[Acute Cholecystitis]]** |
| **Stomach** | T7 to T9 | Anterior epigastrium (above the umbilicus). | **[[Peptic Ulcer Disease]]**, **[[Gastritis]]** |
| **Appendix** | T10 to T11 | Periumbilical region. | **Early Appendicitis** |
| **[[Ureter]] / Renal Pelvis** | T11 to L1 | Testicle or inner thigh. | **Ureteral Colic**, **Nephrolithiasis** |

*Mnemonic for Heart Referred Pain:*
**C**hest, **A**rm, **N**eck, **J**aw (**CAN J**) – Pain originating from the heart refers to the **C**hest, left **A**rm, **N**eck, and **J**aw due to shared C3-T5 innervation.

## Dual Transmission of Abdominal Pain (Visceral Pathway vs. Parietal Pathway)

Pain originating from the abdominal and thoracic viscera is frequently localized to two distinct surface areas simultaneously. This classic clinical presentation occurs due to the dual transmission of pain through a **referred visceral pathway** and a **direct parietal pathway**.

*   **Visceral Pain Transmission:** Conducted via true visceral pain sensory fibers traveling within sympathetic nerve bundles. This pain is poorly localized, often aching or cramping in nature, and is referred to the surface area corresponding to the organ's embryological dermatome.
*   **Parietal Pain Transmission:** Conducted directly into local spinal nerves from the inflamed parietal peritoneum, pleura, or pericardium. This pain is sharp and highly localized directly over the painful organ.

### Case Example: [[Acute Appendicitis]]
1.  **Early Stage (Visceral Pain):** Pain impulses travel from the inflamed appendix via visceral pain fibers in sympathetic nerve bundles, entering the spinal cord at approximately T10 or T11. The patient feels a diffuse, aching, and cramping pain referred to the region around the umbilicus.
2.  **Late Stage (Parietal Pain):** As the inflammatory process progresses, the appendix physically touches and irritates the adherent parietal peritoneum of the abdominal wall. Pain impulses now travel directly via local spinal nerves, causing a sharp, severe, and highly localized pain directly over the irritated peritoneum in the right lower quadrant of the abdomen.

> [!warning] Diagram Alert
> illustration showing the dual transmission of pain signals from an inflamed appendix demonstrating early referred periumbilical pain via sympathetic visceral fibers and late localized right lower quadrant pain via direct parietal nerves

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
