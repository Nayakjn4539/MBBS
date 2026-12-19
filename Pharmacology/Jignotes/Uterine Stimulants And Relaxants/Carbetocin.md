---
status: pending
tags: []
subject: Pharmacology
topic: Uterine Stimulants And Relaxants
up: 321
---
# Carbetocin

> *Note: The provided sources extensively cover standard [[uterine stimulants]] (oxytocics) such as [[oxytocin]], ergometrine, and [[prostaglandins]], but do not contain specific information regarding Carbetocin. The following notes on Carbetocin are drawn from external medical knowledge to provide a complete answer. Please independently verify this information.*


## Overview
Carbetocin is a long-acting synthetic octapeptide analogue of human oxytocin. It belongs to the pharmacological class of uterine stimulants (also known as oxytocic agents or ecbolics), which are drugs utilized primarily in obstetrics to stimulate uterine contractions and manage bleeding.

## Mechanism of Action
*   **Receptor Binding:** Carbetocin acts as an agonist at peripheral oxytocin receptors located on the smooth muscle cells of the myometrium.
*   **Signal Transduction:** Activation of these [[G-protein coupled receptors]] triggers an intracellular cascade involving the phospholipase C pathway.
*   **Calcium Influx:** This leads to an increase in intracellular calcium via both the influx of extracellular calcium and release from the [[Release of Calcium Ions by Sarcoplasmic Reticulum|sarcoplasmic reticulum]].
*   **Uterine Contraction:** The elevated calcium levels stimulate the contractile proteins, resulting in rhythmic, coordinated uterine contractions, increased uterine tone, and mechanical compression of the uterine spiral blood vessels, which effectively arrests bleeding.

> [!warning] Diagram Alert
> flowchart illustrating the intracellular calcium release mechanism upon carbetocin binding to myometrial oxytocin receptors

## Pharmacokinetics
The primary clinical advantage of Carbetocin over natural oxytocin lies in its extended pharmacokinetic profile. 

*   **Administration:** It is administered as a single intravenous bolus or via intramuscular injection. 
*   **Onset of Action:** Extremely rapid; uterine contractions typically commence within 2 minutes of administration.
*   **Duration of Action:** The firm uterine tone is maintained for approximately 60 minutes after a single IV dose. 
*   **Metabolism & Half-Life:** It is resistant to rapid degradation by enzymes like oxytocinase. Its half-life is approximately 40 minutes.

### Comparison of Oxytocin and Carbetocin

| Feature | Oxytocin | Carbetocin |
| :--- | :--- | :--- |
| **Structure** | Natural nonapeptide | Synthetic octapeptide analogue |
| **Half-Life** | Short (3 to 5 minutes) | Long (~40 minutes) |
| **Administration** | Requires continuous intravenous infusion | Single intravenous bolus or intramuscular injection |
| **Duration of Action** | Short-acting | Long-acting (~60 minutes) |

## Clinical Indications
*   **Primary Indication:** Prevention of uterine atony and [[postpartum hemorrhage]] following delivery of the infant by [[cesarean section]] under epidural anesthesia or spinal anesthesia.
*   **Secondary Indication:** Prevention of postpartum hemorrhage following vaginal delivery (based on specific regional clinical guidelines).

## Adverse Effects
The side effect profile of Carbetocin is very similar to that of oxytocin but lasts longer due to its extended half-life. 
*   **Cardiovascular:** Hypotension, reflex [[tachycardia]], and flushing. Rapid administration of powerful oxytocic agents can precipitate severe cardiovascular collapse.
*   **Gastrointestinal:** Nausea, vomiting, [[Chronic abdominal pain|abdominal pain]], and a metallic taste in the mouth.
*   **Neurological:** Headache, dizziness, and tremors.

## Contraindications
*   **Pregnancy and Labor (Prior to delivery):** Similar to the risks seen with excessive oxytocin, administering Carbetocin before the baby is delivered is absolutely contraindicated. Its prolonged action can cause unremitting uterine hyperstimulation or uterine tetany, which can easily lead to fetal distress, fetal hypoxia, or catastrophic [[uterine rupture]]. 
*   **Hypersensitivity:** Known allergy to carbetocin or oxytocin.
*   **Cardiovascular Conditions:** Use with extreme caution or avoid in patients with severe [[Cardiovascular Diseases|cardiovascular disease]] due to the drug's hypotensive and tachycardic properties.
*   **Hepatic or Renal Impairment:** Must be used with caution as pharmacokinetics may be altered.

## Mnemonic for Carbetocin
To remember the key high-yield points, use the mnemonic **CARBET**:
*   **C**esarean section (Main indication is post-cesarean delivery)
*   **A**tony prevention (Prevents a relaxed, bleeding uterus)
*   **R**eceptor agonist (Acts on oxytocin receptors)
*   **B**olus administration (Given as a single dose; no infusion needed)
*   **E**xtended half-life (~40 mins vs 3-5 mins for oxytocin)
*   **T**achycardia & hypotension (Major cardiovascular side effects to monitor)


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
