---
status: pending
tags: []
subject: Physiology
topic: Urinary System
up: 307
---

# Urethral Sphincters

### Urethral Sphincters: Functional Anatomy and Physiology

The urethral sphincters are critical muscular structures located along the [[urethra]] that regulate urinary continence and control the release of urine from the [[urinary bladder]] during [[micturition]]. There are two anatomically and functionally distinct sphincters: the internal urethral sphincter and the external urethral sphincter.

> [!warning] Diagram Alert
> Anatomy of the male and female urinary bladder, urethra, and the relative locations of the internal and external urethral sphincters

#### 1. Internal Urethral Sphincter (IUS)
The internal urethral sphincter is located at the junction of the bladder and the urethra (the bladder neck). 

*   **Muscle Type:** It is composed of smooth muscle. Interestingly, its muscle bundles pass on either side of the urethra and do not completely encircle it like a true anatomical ring. 
*   **Control:** It operates under involuntary control.
*   **Innervation:** It receives autonomic innervation.
    *   ***Sympathetic Stimulation:*** Maintains resting tone and keeps the sphincter closed to ensure continence during bladder filling. 
    *   ***Parasympathetic Stimulation:*** During the micturition reflex, parasympathetic activity causes the detrusor muscle to contract while simultaneously relaxing the trigone and the internal urethral sphincter to allow urine flow.
*   **Special Function in Males:** During ejaculation, sympathetic stimulation causes the rapid contraction of the internal urethral sphincter. This prevents the reflux of semen into the bladder, a condition known as retrograde ejaculation. 

#### 2. External Urethral Sphincter (EUS)
The external urethral sphincter (also known as the sphincter of the membranous urethra) is located farther distally along the urethra. 

*   **Muscle Type:** It is composed of striated muscle (skeletal muscle).
*   **Control:** It operates under conscious, voluntary control, allowing a person to delay micturition even when involuntary spinal reflexes attempt to empty the bladder.
*   **Innervation:** It is supplied by somatic nerve fibers traveling via the pudendal nerve. The motor neurons governing this sphincter are housed in a highly specialized area of the ventral horn of the sacral spinal cord known as the Onuf nucleus.
*   **Mechanism of Action:** To prevent urination, the somatic efferents continuously stimulate the sphincter to remain contracted. During voluntary voiding, these perineal muscles and the external urethral sphincter are consciously relaxed to permit urine expulsion.

### Comparison of Urethral Sphincters

| Feature | Internal Urethral Sphincter | External Urethral Sphincter |
| :--- | :--- | :--- |
| **Location** | Bladder neck | Membranous urethra |
| **Muscle Tissue** | Smooth muscle | Striated muscle |
| **Nervous Control** | Involuntary ([[Autonomic nervous system]]) | Voluntary (Somatic nervous system) |
| **Primary Nerve Supply** | Sympathetic & Parasympathetic fibers | Pudendal nerve (motor neurons in Onuf nucleus) |
| **Resting State** | Contracted (maintains continence) | Contracted (tonic somatic firing) |
| **Response during Voiding** | Relaxes (via parasympathetic signals) | Relaxes (via inhibition of somatic firing) |
| **Reproductive Role** | Prevents retrograde ejaculation (males) | None |

> **Mnemonic to Remember Urethral Sphincter Control:**
> * **I**nternal = **I**nvoluntary (Smooth muscle)
> * **E**xternal = **E**xecutive control (Voluntary, Skeletal muscle)

### Integration during the Micturition Reflex
The coordination of both sphincters with the urinary bladder is essential for proper urinary function:
1.  **Filling Phase:** The bladder pressure remains low. The internal urethral sphincter is kept closed via sympathetic tone. The external urethral sphincter remains tonically contracted via the pudendal nerve to prevent leakage.
2.  **Voiding Phase:** Stretch receptors in the bladder wall trigger the micturition reflex. Parasympathetic efferents cause the detrusor muscle to contract and the internal urethral sphincter to relax. Higher brain centers (such as the pontine micturition center) simultaneously inhibit the Onuf nucleus, ceasing the firing of the pudendal nerve, which relaxes the external urethral sphincter, allowing urine to pass out of the body.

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
