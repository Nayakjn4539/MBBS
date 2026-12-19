---
status: pending
tags: []
subject: Physiology
topic: Urinary System
up: 310
---
### Abnormalities of Micturition and Bladder Dysfunctions

Abnormalities of [[micturition]] generally arise from neural lesions that disrupt the normal reflex arc or the higher central nervous system control of the [[urinary bladder]]. These dysfunctions can be broadly classified into four major types based on the site of the neurological lesion.

#### 1. Atonic Bladder (Sensory Paralytic Bladder)
An atonic bladder occurs due to the selective destruction of sensory (afferent) nerve fibers traveling from the urinary bladder to the spinal cord.
*   **Causes:** Crush injuries to the sacral dorsal roots or neurosyphilis (a condition specifically referred to as [[tabes dorsalis]]).
*   **Pathophysiology:** Because the afferent signals conveying bladder stretch are destroyed, the micturition reflex is completely abolished. The patient loses all sensation of bladder fullness.
*   **Clinical Features:** The bladder becomes hypotonic, flaccid, thin-walled, and extremely distended. Urine accumulates until the intravesical pressure overcomes the sphincter resistance, causing urine to dribble out a few drops at a time. This presentation is known as **overflow incontinence**. When caused by syphilis, it is termed a **tabetic bladder**.

#### 2. Autonomous Neurogenic Bladder (Decentralized Bladder)
This condition arises when both the afferent (sensory) and efferent (motor) nerves to the bladder are destroyed, completely disconnecting the bladder from the spinal cord.
*   **Causes:** Tumors of the cauda equina or filum terminale, or severe pelvic trauma.
*   **Pathophysiology & Features:** 
    *   Initially, the bladder is flaccid and distended, similar to an atonic bladder.
    *   Gradually, the intrinsic smooth muscle of the detrusor muscle becomes active, generating many spontaneous contraction waves. 
    *   The bladder eventually becomes shrunken, and the bladder wall severely hypertrophies. 
    *   Urine is expelled in dribbles. The hyperactive state of the muscle in this phase is a classic manifestation of **denervation hypersensitivity**.

#### 3. Automatic Bladder (Spastic Neurogenic Bladder)
This dysfunction occurs secondary to a **spinal cord transection** above the sacral region, leaving the sacral micturition centers intact but disconnected from higher brain control.
*   **Pathophysiology & Clinical Progression:**
    *   **Phase of [[Spinal Shock]]:** Immediately following the transection, the bladder becomes completely flaccid and unresponsive due to the sudden loss of facilitatory impulses from the brainstem. The bladder overfills, leading to overflow incontinence.
    *   **Phase of Recovery:** After the shock resolves, the excitability of the micturition reflex returns. However, there is no voluntary control. The bladder empties periodically, spontaneously, and involuntarily. The bladder capacity drastically decreases, and the detrusor muscle becomes spastic and hypertrophied.
    *   **Phase of Failure:** Often, severe and recurrent **urinary tract infection** (UTI) occurs, which exacerbates reflex activity and worsens the condition.

#### 4. Uninhibited Neurogenic Bladder
An uninhibited bladder is characterized by frequent and relatively uncontrolled micturition resulting from a partial loss of upper motor neuron control.
*   **Causes:** Partial damage to the spinal cord or brain stem that specifically interrupts the inhibitory signals descending from the cerebral cortex or midbrain.
*   **Pathophysiology:** While the inhibitory signals are lost, the facilitatory impulses remain intact. This causes the sacral **micturition center** to become continually hyper-excitable.
*   **Clinical Features:** The threshold for the voiding reflex is remarkably lowered. Even a small accumulation of urine triggers an uncontrollable micturition reflex. Bladder capacity is significantly reduced.

---

### Summary of Neurogenic Bladder Dysfunctions

| Type of Bladder | Lesion Site | Pathophysiology | Clinical Presentation |
| :--- | :--- | :--- | :--- |
| **Atonic Bladder** | Sensory (afferent) nerve fibers (e.g., dorsal roots) | Loss of stretch sensation; reflex abolished | Distended, thin-walled bladder; overflow incontinence |
| **Autonomous Bladder** | Afferent & efferent nerves (e.g., cauda equina) | Complete denervation; intrinsic muscle activity takes over | Shrunken, hypertrophied bladder; continuous dribbling; denervation hypersensitivity |
| **Automatic Bladder** | Spinal cord transection above sacral segments | Loss of higher control; sacral reflex arc intact but hyperactive | Involuntary, periodic emptying; spastic and hypertrophied detrusor muscle |
| **Uninhibited Bladder** | Inhibitory pathways in brain stem or cortex | Loss of central inhibition; facilitatory signals dominate | Frequent, uncontrolled voiding of small volumes; reduced capacity |

> [!warning] Diagram Alert
> flowchart showing the neural control of micturition and the sites of neural lesions causing atonic, autonomous, automatic, and uninhibited bladders

> **Mnemonic:** To remember the neural deficits, think of **AAA**:
> *   **A**tonic = **A**fferent lost (Sensory)
> *   **A**utonomous = **A**ll nerves lost (Afferent + Efferent)
> *   **A**utomatic = **A**bove sacral (Spinal transection)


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
