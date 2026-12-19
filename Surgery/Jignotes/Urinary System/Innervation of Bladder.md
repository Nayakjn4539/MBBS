---
status: pending
tags: []
subject: Surgery
topic: Urinary System
up: 411
---

# Innervation of Bladder

### Innervation of the Urinary Bladder

The urinary bladder receives a complex nerve supply involving the **autonomic nervous system** (sympathetic and parasympathetic) and the **somatic nervous system**. These systems coordinate to allow for two opposing functions: low-pressure storage of urine and efficient, voluntary voiding.

> [!warning] Diagram Alert
> Schematic drawing of the bladder innervation showing the spinal cord levels (T10-L2 and S2-S4), the Hypogastric nerve, Pelvic nerve, and Pudendal nerve connecting to the detrusor muscle, internal sphincter, and external sphincter.

#### 1. Autonomic Innervation

The autonomic supply controls the involuntary smooth muscle of the bladder (detrusor muscle) and the internal urethral sphincter.

**A. Sympathetic Nervous System (Storage Phase)**
*   **Origin:** Spinal segments **T10 to L2**.
*   **Nerve Pathway:** Fibers travel via the **inferior hypogastric nerve** (or presacral nerve).
*   **Neurotransmitter:** [[Norepinephrine|Noradrenaline]].
*   **Mechanism of Action:**
    *   **Relaxation of the Bladder Body:** Stimulation of **Beta-3 adrenergic receptors** in the detrusor muscle causes relaxation, facilitating urine storage.
    *   **Contraction of the Bladder Base/Neck:** Stimulation of **Alpha-1 adrenergic receptors** at the bladder base and urethra causes contraction, preventing urine leakage.

**B. Parasympathetic Nervous System (Voiding Phase)**
*   **Origin:** Spinal segments **S2, S3, and S4**.
*   **Nerve Pathway:** Fibers travel via the **pelvic splanchnic nerves** (nervi erigentes).
*   **Neurotransmitter:** [[Acetylcholine]].
*   **Mechanism of Action:**
    *   Stimulation of **[[Muscarinic receptors]]** on the detrusor muscle leads to contraction, increasing intravesical pressure to expel urine.

#### 2. Somatic Innervation

The somatic supply provides voluntary control over micturition.

*   **Origin:** **S2, S3, and S4** spinal segments, specifically from **Onuf's nucleus** in the anterior horn of the spinal cord.
*   **Nerve Pathway:** Fibers travel via the **pudendal nerve**.
*   **Neurotransmitter:** Acetylcholine.
*   **Mechanism of Action:**
    *   Acts on **[[Nicotinic receptors]]** on the striated muscle of the **external urethral sphincter**.
    *   Causes contraction of the sphincter, maintaining continence and allowing voluntary interruption of the urinary stream.

#### 3. Sensory Innervation (Afferent Pathways)

*   **Sensations:** The bladder is innervated by afferent sensory nerves that convey sensations of stretch (filling), temperature, and pain.
*   **Pathways:**
    *   **Sympathetic fibers:** Carry sensations of fullness and pain (e.g., from distension or spasm).
    *   **Parasympathetic fibers:** Carry sensations of bladder stretch which triggers the micturition reflex.

---

### Summary of Bladder Neuropharmacology

| Nervous System | Origin | Nerve | Neurotransmitter | Receptor | Action on Bladder |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Sympathetic** | T10–L2 | Hypogastric nerve | Noradrenaline | Beta-3 | Relaxation of detrusor (Storage) |
| | | | | Alpha-1 | Contraction of bladder neck (Storage) |
| **Parasympathetic** | S2–S4 | Pelvic nerve | Acetylcholine | Muscarinic | Contraction of detrusor (Voiding) |
| **Somatic** | S2–S4 | Pudendal nerve | Acetylcholine | Nicotinic | Contraction of external sphincter (Voluntary Control) |,

---

### Clinical Correlates: Neuropathic Bladder

Lesions at different levels of the spinal cord or neural pathways result in distinct patterns of bladder dysfunction.

*   **Lesions at the Bladder Centre (S2-S4):**
    *   **Pathology:** Injury to the conus medullaris or cauda equina destroys the detrusor motor centre.
    *   **Effect:** Paralysis of the detrusor muscle (lower motor neuron lesion).
    *   **Clinical Presentation:** The bladder becomes flaccid and distended. The patient retains urine until the intravesical pressure overcomes sphincter resistance, resulting in **overflow incontinence**. The patient may use abdominal muscles or suprapubic compression (Credé's maneuver) to assist emptying.

*   **Lesions Above the Sacral Centre (Suprasacral):**
    *   **Pathology:** Injury to the spinal cord above the lumbar enlargement (T12/L1 level).
    *   **Effect:** The micturition reflex arc remains intact but is cut off from higher cortical inhibition (upper motor neuron lesion).
    *   **Clinical Presentation:** Initially, there is a phase of retention due to [[spinal shock]]. Later, reflexes reappear and become uninhibited, leading to an **automatic bladder** (or spastic bladder). The bladder empties reflexively and involuntarily when intravesical pressure rises to a certain point.

*   **Peripheral Nerve Lesions:**
    *   Diseases affecting the peripheral nerves (e.g., [[Diabetes Mellitus]], [[Tabes Dorsalis]]) can inhibit the sensation of bladder fullness or the reflex arc.
    *   **Clinical Presentation:** **Chronic retention** with a large, painless, distended bladder. The patient may present with overflow incontinence and loss of anal tone/sensation.

### Mnemonic
*   **S**ympathetic **S**tores: (Hypogastric n. -> Beta3 relax detrusor, Alpha1 contract neck).
*   **P**arasympathetic **P**ours: (Pelvic n. -> Muscarinic contract detrusor).
*   **P**udendal **P**revents (leaks): (Somatic -> Nicotinic contract external sphincter).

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
