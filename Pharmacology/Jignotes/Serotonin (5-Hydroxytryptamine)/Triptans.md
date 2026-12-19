---
status: pending
tags: []
subject: Pharmacology
topic: Serotonin (5-Hydroxytryptamine)
up: 135
---

# Triptans

## Overview
Triptans are a class of selective serotonin agonists that specifically target 5-HT1B/1D receptors (and to some extent 5-HT1F receptors). They are rapidly acting agents utilized primarily to abort acute attacks of [[migraine]]. 

**Examples of Triptans:**
*   Sumatriptan (the prototype drug)
*   Rizatriptan
*   Zolmitriptan
*   Naratriptan
*   Almotriptan
*   Eletriptan
*   Frovatriptan

## Mechanism of Action
Triptans exert their therapeutic effect by acting as agonists at 5-HT1B/1D receptors located on small peripheral nerves innervating the intracranial vasculature and arterio-venous shunts in the carotid artery. This activation leads to three primary actions:
1.  **Vasoconstriction**: They cause profound constriction of dilated cranial blood vessels and arterio-venous shunts, diverting blood flow back to the brain parenchyma.
2.  **Neural Inhibition**: They inhibit trigeminal nerve transmission.
3.  **Anti-inflammatory**: They suppress the release of inflammatory neuropeptides, thereby diminishing neurogenic inflammation and the extravasation of plasma proteins across dural vessels.

> [!warning] Diagram Alert
> Flowchart demonstrating the mechanism of action of triptans on 5-HT1B/1D receptors leading to cranial vasoconstriction, inhibition of inflammatory mediator release, and blockade of trigeminal pain transmission

## Indications
*   **Acute Migraine**: First-line therapy for the acute treatment of moderate to severe migraine attacks (with or without aura) that do not respond to simple [[Teratology and prescribing in pregnancy#Analgesics|analgesics]] or NSAIDs.
*   **Important Note**: They are **not** indicated for the [[Mycobacterium Tuberculosis#Prophylaxis|prophylaxis]] of migraine.

## Pharmacokinetics
*   **Sumatriptan**:
    *   **Routes**: Can be administered orally, subcutaneously, or intranasally.
    *   **Speed of Onset**: Subcutaneous injection is the overall fastest-acting route (effects seen in 10-20 minutes). 
    *   **Absorption**: Poor oral bioavailability (approximately 15%).
    *   **Distribution**: Does not readily cross the Blood-Brain Barrier.
    *   **Metabolism & Excretion**: Rapidly metabolized by the MAO-A isoenzyme with metabolites excreted in the urine.
    *   **Half-life**: Short plasma half-life (~1.5–2 hours), which may necessitate a repeat dose if the headache recurs within 24 hours.
*   **Rizatriptan**: Noted as the fastest-acting oral triptan.
*   **Frovatriptan**: Distinguished by a very long half-life (~26 hours).
*   **Naratriptan**: Possesses the highest oral bioavailability (~70%).

### Pharmacokinetic Comparison of Triptans
| Drug | Oral Bioavailability (%) | Tmax (hr) | Plasma Half-Life (hr) |
| :--- | :--- | :--- | :--- |
| Sumatriptan | ~15 | 1.5–2 | ~2 |
| Frovatriptan | 25 | 2–4 | 26 |
| Rizatriptan | 45 | 1–1.5 | 2–3 |
| Zolmitriptan | 40 | 1.5–2 | 2–3 |
| Naratriptan | 70 | 2–3 | 6 |

## Adverse Effects
Side effects are generally mild, dose-related, and more frequent following subcutaneous administration. 
*   **Chest/Head Symptoms**: Sensations of tightness, pressure, or heaviness in the chest, neck, and head (attributed to mild coronary vasoconstriction).
*   **Cardiovascular**: Slight rise in [[blood pressure]], [[bradycardia]], coronary vasospasm, and rarely [[Myocardial Infarction)|myocardial infarction]] or [[Common pre-operarive problems and management#Arrhythmias|arrhythmias]].
*   **Neurological**: Dizziness, weakness, feeling of heat, and paresthesias in the limbs.
*   *Advantage*: Unlike ergotamine, triptans tend to suppress the nausea and vomiting associated with the migraine attack rather than accentuate it.

## Contraindications
Due to their vasoconstrictive properties, triptans are contraindicated in:
*   Ischaemic heart disease (e.g., [[angina pectoris]], history of myocardial infarction)
*   Uncontrolled [[Systemic hypertension|hypertension]]
*   Peripheral vascular disease
*   History of [[epilepsy]] or [[seizures]]
*   Severe hepatic impairment or renal impairment
*   Pregnancy

### Mnemonic for Contraindications
**"TRIP"**
*   **T** - Trouble with Heart (Ischaemic heart disease, coronary vasospasm)
*   **R** - Renal & hepatic impairment
*   **I** - Increased blood pressure (hypertension)
*   **P** - Peripheral vascular disease & Pregnancy

## Drug Interactions
*   **[[Ergot Alkaloids]]**: Co-administration with ergotamine or dihydroergotamine is strictly contraindicated. They should not be administered within 24 hours of each other to prevent severe, cumulative vasoconstriction.
*   **Monoamine oxidase inhibitors (MAOIs)**: Can block the metabolism of sumatriptan, leading to increased toxicity.
*   **Serotonergic Drugs**: Concurrent use with [[Selective serotonin reuptake inhibitors]] (SSRIs), Serotonin-norepinephrine reuptake inhibitors (SNRIs), or [[Lithium]] significantly increases the risk of developing life-threatening serotonin syndrome.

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
