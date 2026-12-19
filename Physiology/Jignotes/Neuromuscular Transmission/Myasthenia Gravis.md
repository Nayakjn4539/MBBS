---
status: pending
tags: []
subject: Physiology
topic: Neuromuscular Transmission
up: 111
---

# Myasthenia Gravis

### Definition
Myasthenia Gravis is a serious, and occasionally fatal, autoimmune disease of the neuromuscular junction. It is clinically characterized by progressive weakness and fatigability of skeletal muscles that worsens with repeated or sustained activity and improves with rest. 

### Epidemiology
* **Prevalence:** Occurs in approximately 25 to 125 per 1 million people worldwide.
* **Age and Gender Distribution:** Demonstrates a bimodal distribution:
  * Peaks in the **20s**, predominantly affecting women.
  * Peaks in the **60s**, predominantly affecting men.

### Pathophysiology
The core defect in Myasthenia Gravis is a failure of neuromuscular transmission due to a marked reduction in available receptors at the motor end plate.

* **Role of Autoantibodies:** The body produces circulating autoantibodies directed against the skeletal muscle type of nicotinic cholinergic receptors (AChR).
* **Mechanisms of Receptor Loss:** These autoantibodies impair neuromuscular transmission via three primary mechanisms:
  1. **Receptor Blockade:** They directly compete with [[acetylcholine]] (Cholinergic Transmission) and bind to the AChR, blocking the [[Neurotransmitter Exocytosis|neurotransmitter]] from attaching.
  2. **Receptor Degradation:** They cross-link adjacent receptors, triggering rapid [[endocytosis]] and subsequent destruction of the receptors.
  3. **Structural Damage:** They induce localized damage, altering the morphology of the neuromuscular junction. 
* **Morphological Changes:** The normal architecture of the motor end plate is destroyed. The postsynaptic folds become flattened and simplified, and the synaptic clefts appear sparse, shallow, and abnormally wide (or entirely absent). There is a **70% to 90% decrease** in the number of receptors per end plate.
* **Reduction of the Safety Factor:** In a healthy neuromuscular junction, the amount of ACh released per [[action potential]] easily generates an [[end plate potential]] (EPP) well above the threshold needed to trigger a muscle action potential (a high safety factor). In Myasthenia Gravis, the massive loss of receptors causes the EPP amplitude to fall below this threshold, leading to failure of [[Mechanism of Skeletal Muscle Contraction|muscle contraction]].
* **Presynaptic Rundown Effect:** During repetitive nerve stimulation, the amount of ACh released per impulse normally declines slightly (presynaptic rundown). While a normal motor end plate easily tolerates this, the compromised safety factor in Myasthenia Gravis means this normal rundown leads to progressively feebler contractile responses, manifesting clinically as [[muscle fatigue]].

> [!warning] Diagram Alert
> Comparison of a normal neuromuscular junction versus Myasthenia Gravis highlighting flattened postsynaptic folds widened synaptic clefts and autoantibodies blocking nicotinic acetylcholine receptors

### Clinical Features
* **Muscle Fatigue:** The hallmark symptom; weakness worsens with exercise and improves following a period of rest.
* **Clinical Forms:**
  1. **Ocular Form:** Primarily affects the [[extraocular muscles]], leading to [[ptosis]] (drooping eyelids) and [[diplopia]] (double vision).
  2. **Generalized Form:** Involves widespread skeletal muscle weakness, including facial, masticatory, and limb muscles.
* **Severe Complications:** In severe cases, profound weakness of the [[respiratory muscles]] (e.g., the diaphragm) can lead to life-threatening respiratory failure.

### Associated Conditions
Patients with Myasthenia Gravis share a strong genetic predisposition to autoimmune disorders.
* **Thymic Abnormalities:** The thymus gland is highly implicated in the pathogenesis (likely supplying sensitized [[helper T cells]] that cross-react with [[acetylcholine receptors]]).
  * **[[Thymic hyperplasia]]** is present in the majority of patients.
  * **[[Thymoma]]** (tumors of the thymus) occurs in 10% to 15% of patients.
* **Other Autoimmune Diseases:** High comorbidity with conditions like [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]], [[systemic lupus erythematosus]], and [[polymyositis]]. Approximately 30% of patients have a maternal relative with an autoimmune disorder.

### Diagnosis
* **Electrophysiology:** An electromyogram (EMG) demonstrates a characteristic **decremental response** to repetitive nerve stimulation.
* **Pharmacological Testing:** Immediate, temporary improvement of muscle strength following the administration of a short-acting acetylcholinesterase inhibitor.
* **Serology:** Detection of circulating anti-AChR antibodies in the blood.

### Treatment and Management

| Treatment Modality | Examples / Interventions | Mechanism of Action |
| :--- | :--- | :--- |
| **Acetylcholinesterase Inhibitors** | Neostigmine, Pyridostigmine, Physostigmine | Inhibits the enzyme acetylcholinesterase, preventing the breakdown of ACh in the [[synaptic cleft]]. This allows a higher concentration of ACh to partially overcome the receptor deficit. |
| **Immunosuppressive Drugs** | Prednisone, [[Azathioprine]], [[Cyclosporine]] | Suppresses the production of autoantibodies by the immune system, decreasing the autoimmune attack on the motor end plate. |
| **Blood Purification** | Plasma exchange (Plasmapheresis) | Physically removes the destructive circulating autoantibodies directly from the [[Blood\|blood plasma]]. |
| **Surgical Intervention** | Thymectomy | Surgical removal of the thymus gland. Highly indicated if a thymoma is present, but also performed to induce disease remission even in patients without a tumor (induces remission in 35% and improves symptoms in 45%). |

*Mnemonic for Myasthenia Gravis Treatment:*
Remember **"TIE"** to tie up the loose ends of muscle weakness:
* **T**hymectomy
* **I**mmunosuppressants
* **E**nzyme inhibitors (Acetylcholinesterase inhibitors)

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
