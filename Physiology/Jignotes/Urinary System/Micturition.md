---
status: pending
tags: []
subject: Physiology
topic: Urinary System
up: 308
---

# Micturition

Micturition is the physiological process whereby the [[urinary bladder]] empties when it becomes filled. It consists of a progressive filling phase followed by an active emptying phase driven by a nervous reflex called the micturition reflex, which can be facilitated or inhibited by higher brain centers.

### Functional Anatomy of the Urinary Bladder
The urinary bladder is a smooth muscle chamber consisting of two primary parts:
*   **Body:** The major part of the bladder where urine collects.
*   **Neck (Posterior Urethra):** A funnel-shaped extension of the body passing inferiorly and anteriorly into the urogenital triangle, connecting with the urethra.

Key muscular structures involved in micturition include:
1.  **Detrusor muscle:** The smooth muscle of the bladder wall. Its fibers extend in all directions, fusing to form a functional syncytium with low-resistance electrical pathways. Contraction of the detrusor can rapidly increase intravesical pressure to 40–60 mm Hg to empty the bladder.
2.  **Internal urethral sphincter:** Formed by smooth muscle bundles passing on either side of the urethra. It is involuntary and typically remains closed. In males, its primary function is to prevent the reflux of semen into the bladder during ejaculation.
3.  **External urethral sphincter:** Located further along the urethra, consisting of skeletal muscle. It is under voluntary control and can be consciously contracted to prevent urination.

### Innervation of the Urinary Tract

The neural control of micturition involves a complex interplay between the autonomic and somatic nervous systems.

| Nerve System | Nerve Name | Spinal Origin | Effector Target | Function |
| :--- | :--- | :--- | :--- | :--- |
| **Parasympathetic** | Pelvic nerve | S2–S4 | Detrusor muscle, Internal urethral sphincter | **Emptying:** Stimulates detrusor contraction and relaxes the internal sphincter. |
| **Sympathetic** | Hypogastric nerve | L2 | Blood vessels, Internal urethral sphincter | **Storage:** Little effect on bladder contraction; primarily regulates blood vessels and causes internal sphincter contraction (prevents retrograde ejaculation). |
| **Somatic** | Pudendal nerve | S2–S4 (Onuf nucleus) | External urethral sphincter | **Voluntary Control:** Maintains tonic contraction to retain urine; consciously relaxes to allow voiding. |

> **Mnemonic for Bladder Innervation:**
> *   **P**arasympathetic **P**ees (Stimulates voiding)
> *   **S**ympathetic **S**tores (Inhibits voiding, constricts sphincter)
> *   **P**udendal **P**revents (Voluntary control to prevent pee)

### The Micturition Reflex

The micturition reflex is an autonomic spinal cord reflex that operates in the following sequential steps:
1.  **Filling and Sensory Input:** As urine accumulates, stretching of the bladder wall stimulates mechanoreceptors. 
2.  **Afferent Transmission:** Sensory signals travel via the pelvic nerve to the sacral spinal cord (S2–S4).
3.  **Efferent Transmission:** Parasympathetic efferent signals return to the bladder via the pelvic nerve, releasing acetylcholine and ATP.
4.  **Muscular Response:** The detrusor muscle contracts and the internal urethral sphincter relaxes.
5.  **Voluntary Component:** If the time is appropriate for voiding, cortical centers decrease somatic stimulation via the pudendal nerve, causing relaxation of the external urethral sphincter.
6.  **Accessory Muscle Action:** Contraction of abdominal muscles and the descent of the diaphragm increase intra-abdominal pressure, assisting in the complete expulsion of urine.

> [!warning] Diagram Alert
> Micturition reflex pathway showing sensory afferents from the bladder wall traveling to the sacral spinal cord and efferent parasympathetic, sympathetic, and somatic pathways innervating the detrusor muscle and sphincters

### Higher Brain Center Control
While micturition is a spinal reflex, it is heavily modulated by higher central nervous system centers:
*   **Facilitatory Centers:** Located in the pons (specifically Barrington's nucleus or the pontine micturition center) and posterior hypothalamus.
*   **Inhibitory Centers:** Located in the midbrain.
*   **Highest Center:** The paracentral lobule of the cerebral cortex provides voluntary inhibition or facilitation, allowing a person to consciously delay voiding or initiate it even when the bladder is nearly empty.

### Cystometrogram

A [[cystometrogram]] is a graphical plot of intravesical pressure against the volume of fluid in the bladder, used to evaluate bladder function.

*   **Phase Ia (Initial Rise):** A slight rise in pressure when the first 50 mL of urine accumulates.
*   **Phase Ib (Plateau):** A long, nearly flat segment as volume increases from 50 mL to 300 mL. The pressure remains relatively constant due to the Law of Laplace (Pressure = 2 × Tension / Radius). As the bladder fills, the increase in tension is offset by the increase in the radius of the bladder.
*   **Phase II (Sharp Rise):** A sudden, sharp rise in pressure when the micturition reflex is triggered, usually starting between 300–400 mL.

*Sensory milestones during filling:*
*   **150 mL:** First urge to void.
*   **400 mL:** Marked sense of fullness.
*   **700 mL:** Extremely painful, leading to an imminent loss of voluntary control.

### Abnormalities of Micturition

Neurological lesions disrupt normal bladder function, leading to three distinct clinical presentations:

#### 1. Deafferentation (Sensory Loss)
*   **Cause:** Destruction of sacral dorsal roots (e.g., [[tabes dorsalis]] from neurosyphilis).
*   **Pathophysiology:** Afferent signals are blocked, abolishing all reflex contractions.
*   **Clinical Presentation:** The bladder becomes distended, thin-walled, and hypotonic (atonic bladder). Urine accumulates until it passively dribbles through the sphincter, a condition known as overflow incontinence.

#### 2. Denervation (Sensory and Motor Loss)
*   **Cause:** Destruction of both afferent and efferent nerves (e.g., tumors of the cauda equina or filum terminale).
*   **Pathophysiology:** The bladder is initially flaccid and distended. Over time, the decentralized muscle becomes intrinsically hyperactive due to denervation hypersensitivity.
*   **Clinical Presentation:** The bladder shrinks and the wall hypertrophies, expelling small dribbles of urine continuously without central coordination.

#### 3. Spinal Cord Transection
*   **Cause:** Spinal cord injury above the sacral region.
*   **Pathophysiology & Stages:**
    *   *Stage of Spinal Shock:* The bladder is flaccid and unresponsive initially, resulting in overfilling and overflow incontinence.
    *   *Stage of Recovery:* As spinal shock resolves, the voiding reflex returns but without higher cortical control. 
*   **Clinical Presentation:** Develops into a spastic neurogenic bladder with a decreased capacity and a hypertrophied wall. The bladder empties automatically and uncontrollably whenever a threshold volume is reached.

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
