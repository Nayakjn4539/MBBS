---
status: pending
tags: []
subject: Physiology
topic: Urinary System
up: 306
---

# Innervation of the Urinary Bladder

The [[urinary bladder]] and its associated sphincters are supplied by a complex neural network consisting of parasympathetic nerve fibers, sympathetic nerve fibers, and somatic nerve fibers. This triad of innervation ensures the proper storage of urine and controls the micturition reflex.

> [!warning] Diagram Alert
> innervation of the urinary bladder showing sympathetic parasympathetic and somatic pathways with spinal cord segments

### 1. Parasympathetic Innervation (The "Emptying" System)
The primary motor nerve supply for emptying the urinary bladder is parasympathetic. 
*   **Origin:** Spinal cord segments S2, S3, and S4.
*   **Nerve:** Pelvic nerve (also known as the pelvic splanchnic nerve).
*   **Target Structures:** Detrusor muscle, trigone, and internal urethral sphincter.
*   **Synapse Location:** Preganglionic fibers travel via the pelvic nerve and synapse with postganglionic neurons located directly within the pelvic plexus and the bladder wall. 
*   **Neurotransmitters:** Acetylcholine (cholinergic) and ATP (purinergic).
*   **Function:** Parasympathetic stimulation causes contraction of the detrusor muscle and simultaneous relaxation of the trigone and internal urethral sphincter. This action aggressively expels urine into the [[urethra]] during micturition.

### 2. Sympathetic Innervation (The "Storage" System)
The sympathetic system is primarily responsible for allowing the bladder to fill and store urine without leaking.
*   **Origin:** Upper lumbar spinal cord segments (L1, L2, and L3).
*   **Nerve:** Hypogastric nerve.
*   **Target Structures:** Detrusor muscle, trigone, internal urethral sphincter, and bladder blood vessels.
*   **Function:** 
    *   *Inhibition:* Postganglionic sympathetic axons release norepinephrine which acts on **beta-adrenergic receptors** to inhibit and relax the detrusor muscle, allowing the bladder to expand and store urine.
    *   *Excitation:* Norepinephrine acts on **alpha-adrenergic receptors** to excite and contract the smooth muscle of the trigone and the internal urethral sphincter, preventing urine leakage during the filling phase.
    *   *Special Male Function:* Sympathetic contraction of the bladder neck and internal urethral sphincter prevents the retrograde flow of semen into the bladder during ejaculation.

### 3. Somatic Innervation (The "Voluntary" System)
Somatic innervation provides conscious, voluntary control over the retention and expulsion of urine.
*   **Origin:** Spinal cord segments S2, S3, and S4. The specific somatic motor neurons are located in the Onuf nucleus within the ventral horn of the sacral spinal cord.
*   **Nerve:** Pudendal nerve.
*   **Target Structure:** External urethral sphincter (composed of striated skeletal muscle).
*   **Function:** Maintains tonic contraction of the external urethral sphincter to prevent urine dribbling. During voluntary micturition, these signals are consciously inhibited, allowing the sphincter to relax so that voiding can occur.

### 4. Sensory (Afferent) Innervation
Afferent signals from the bladder are crucial for sensing fullness, pain, and initiating the micturition reflex.
*   **Stretch Receptors:** Located in the bladder wall, these detect the degree of bladder filling. The sensory signals are primarily transmitted to the sacral spinal cord via the pelvic nerve. Once bladder volume reaches critical capacity (usually 300-400 mL), these afferents trigger the parasympathetic micturition reflex.
*   **Pain and Fullness:** Sensations of painful distension and extreme fullness are carried by afferent fibers traveling with both the pelvic nerve and the sympathetic hypogastric nerve pathways.

### Summary of Bladder Innervation

| Nerve System | Origin | Nerve | Target | Primary Action |
| :--- | :--- | :--- | :--- | :--- |
| **Parasympathetic** | S2, S3, S4 | Pelvic nerve | Detrusor muscle, internal urethral sphincter | Contracts detrusor, relaxes sphincter (Promotes Micturition) |
| **Sympathetic** | L1, L2, L3 | Hypogastric nerve | Detrusor muscle, trigone, internal urethral sphincter | Relaxes detrusor, contracts sphincter (Promotes Storage) |
| **Somatic** | S2, S3, S4 (Onuf nucleus) | Pudendal nerve | External urethral sphincter | Voluntary contraction of external sphincter (Prevents Voiding) |

> **Mnemonic for Bladder Innervation:**
> *   **P**arasympathetic = **P**elvic nerve = **P**ees (empties the bladder).
> *   **S**ympathetic = **S**tores urine (relaxes bladder, contracts sphincter).
> *   *S2, S3, S4 keeps the pee off the floor!* (Both the pelvic nerve and pudendal nerve originate here to control emptying and voluntary continence).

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
