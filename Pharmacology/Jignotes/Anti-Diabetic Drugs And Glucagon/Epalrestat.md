---
status: pending
tags: []
subject: Pharmacology
topic: Anti-Diabetic Drugs And Glucagon
up: 264
---

# Epalrestat

*Note: The provided sources only mention **Epalrestat** in the index and do not contain detailed pharmacological information about this drug. The following comprehensive medical notes are derived from external medical knowledge to fulfill your request. You may want to independently verify this information.*

### Epalrestat

**Overview**
**Epalrestat** is an oral medication primarily categorized under drugs used for managing the complications of **[[diabetes mellitus]]**. Unlike typical anti-diabetic agents that aim to lower blood glucose levels (like [[sulfonylureas]] or [[Anti-Diabetic Drugs|metformin]]), Epalrestat is specifically targeted at preventing and treating the microvascular complications of diabetes, most notably **diabetic neuropathy**.

#### Mechanism of Action
* **Inhibition of the Polyol Pathway:** In a chronic hyperglycemic state, the normal pathways for glucose metabolism become saturated. Excess glucose is shunted into the **polyol pathway**.
* **Enzyme Blockade:** Epalrestat acts as a potent and reversible **aldose reductase inhibitor**. Aldose reductase is the rate-limiting enzyme in the polyol pathway that converts glucose into **sorbitol**.
* **Prevention of Osmotic Stress:** Because sorbitol cannot easily cross cell membranes, it accumulates intracellularly (especially in Schwann cells and peripheral nerves). This causes severe osmotic stress, reduces intracellular myo-inositol, and impairs **Na+/K+-ATPase** pump activity. 
* By inhibiting aldose reductase, Epalrestat prevents the intracellular accumulation of sorbitol, thereby protecting the structural and functional integrity of the peripheral nerves.

#### Clinical Indications
* **Diabetic Peripheral Neuropathy:** It is the primary indication for Epalrestat. It is used to ameliorate subjective neuropathic symptoms such as:
  * Numbness
  * Tingling and burning sensations
  * Cramping and pain in the lower extremities
* **Nerve Function Improvement:** It has been shown to improve objective neurological deficits, such as restoring or preventing the further decline of **motor nerve conduction velocity** and **sensory nerve conduction velocity**.

#### Pharmacokinetics
* **Absorption:** Rapidly and well-absorbed from the gastrointestinal tract following oral administration.
* **Distribution:** Highly bound to plasma proteins (predominantly [[albumin]]).
* **Metabolism & Excretion:** It undergoes hepatic metabolism and is primarily excreted via the kidneys into the urine.

#### Adverse Effects
Epalrestat is generally well-tolerated, but it can present with the following side effects:
* **Gastrointestinal:** Nausea, vomiting, abdominal pain, and diarrhea.
* **Hepatic:** Elevation in liver enzymes (AST, ALT), requiring periodic monitoring of liver function.
* **Dermatological:** Hypersensitivity reactions such as skin rashes, erythema, or itching.
* **Renal:** Rarely, it may cause an increase in serum creatinine or blood urea nitrogen (BUN).
* **Urine Discoloration:** Epalrestat can cause a harmless **brownish-red discoloration of the urine**. Patients should be counseled about this benign side effect to prevent unnecessary alarm.

#### Contraindications and Precautions
* **Severe Hepatic Impairment:** Contraindicated due to the risk of exacerbating liver dysfunction.
* **Severe Renal Impairment:** Contraindicated or requires extreme caution as drug clearance may be impaired.
* **Hypersensitivity:** Contraindicated in patients with a known allergy to Epalrestat or its excipients.
* **Pregnancy and Lactation:** Safety is not fully established; it is generally avoided unless the potential benefits heavily outweigh the risks.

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
