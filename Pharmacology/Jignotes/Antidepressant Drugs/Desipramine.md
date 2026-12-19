---
status: pending
tags: []
subject: Pharmacology
topic: Antidepressant Drugs
up: 492
---

# Desipramine

**Overview**
Desipramine is a secondary amine tricyclic antidepressant (2° amine TCA) utilized primarily in the management of depression and related mood disorders. Due to its chemical structure, it offers a distinct, generally more tolerable adverse effect profile compared to its tertiary amine counterparts (such as amitriptyline or [[imipramine]]).

**Mechanism of Action**
* Acts predominantly as a norepinephrine reuptake inhibitor.
* Selectively binds to and blocks the neuronal norepinephrine transporter (NET), thereby increasing the synaptic concentration of [[norepinephrine]] (NE) within the [[central nervous system]]. 
* It has minimal effects on the serotonin transporter (SERT) and dopamine reuptake.

> [!warning] Diagram Alert
> Illustration of a noradrenergic synapse demonstrating the blockade of the presynaptic norepinephrine transporter (NET) by desipramine, leading to increased synaptic norepinephrine levels

**Dosage**
* **Typical Adult Daily Dose:** 100–200 mg/day.

**Pharmacokinetics & Metabolism**
* Undergoes extensive hepatic metabolism via the [[cytochrome P450]] system.
* Primarily metabolized by the CYP2D6 isoenzyme. 
* *Clinical consideration:* Because CYP2D6 is highly polymorphic, patients who are "poor metabolizers" may experience toxic accumulation of the drug and require significant dose reductions, whereas "ultra-rapid metabolizers" may experience therapeutic failure.

**Adverse Effect Profile**
Because desipramine is a secondary amine, it exerts less blockade at histaminic, muscarinic, and alpha-adrenergic receptors compared to tertiary TCAs. However, cardiac toxicity remains a notable concern.

| Adverse Effect Category | Severity Rating | Clinical Manifestation / Notes |
| :--- | :--- | :--- |
| **Sedation** | 0/+ (Minimal) | Very little drowsiness, making it a good choice for patients with psychomotor retardation. |
| **Gastrointestinal Effects**| 0/+ (Minimal) | Negligible GI distress. |
| **Anticholinergic (Anti-ACh) Effects** | + (Mild) | Mild dry mouth, [[constipation]], [[urinary retention]], or blurred vision. |
| **Hypotension** | + (Mild) | Lower risk of orthostatic hypotension due to weaker alpha-adrenergic blockade. |
| **Weight Gain** | + (Mild) | Lower propensity for causing significant weight changes. |
| **Agitation** | + (Mild) | Due to its NE-stimulating properties, it may cause mild jitteriness or excitation. |
| **Seizures** | + (Mild) | Dose-dependent mild lowering of the seizure threshold. |
| **Sexual Effects** | 2+ (Moderate) | Can contribute to sexual dysfunction such as delayed ejaculation or anorgasmia. |
| **Cardiac Effects** | 2+ (Moderate) | Significant risk of [[cardiac arrhythmias]] and conduction delays (e.g., widened QRS interval, QT prolongation), particularly in cases of overdose. |

**Clinical Pearls & Mnemonics**

* **Mnemonic:** Remember the specific advantages and dangers of Desipramine with **"DESI"**:
  * **D**ecreased sedation & anticholinergic effects (compared to tertiary TCAs).
  * **E**levates Norepinephrine predominantly.
  * **S**econdary amine.
  * **I**ncreased cardiac risk (Monitor ECG for widened QRS in toxicity!).

* **Toxicity Management:** In the event of a tricyclic antidepressant overdose, the resulting cardiac arrhythmias (driven by sodium channel blockade in the myocardium) are treated aggressively with intravenous [[sodium bicarbonate]] to overcome the blockade and alkalinize the blood.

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
