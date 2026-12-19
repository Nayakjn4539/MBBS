---
status: pending
tags: []
subject: Anesthesia
topic: Medical Gases And Supply Systems
up: 38
---

# Chloroform

# Chloroform in Anesthesia

## Historical Background and Significance
* **Synthesis:** Chloroform was independently synthesized around 1831 by Moldenhawer, von Liebig, Guthrie, and Soubeiran. 
* **First Clinical Use:** The agent was first used in a clinical setting by Holmes Coote in 1847.
* **Pioneer in Obstetric Anesthesia:** Sir James Simpson, a Scottish obstetrician from Edinburgh, introduced chloroform into clinical practice specifically to relieve the agony of labor pain. Simpson sought an alternative after witnessing the terrible despair of patients undergoing surgery without anesthesia. 
* **Popularization by John Snow:** John Snow, often considered the father of the anesthesia specialty, scientifically investigated and popularized chloroform, using it successfully in over 4,000 patients. His most famous administration was to Queen Victoria for the birth of her eighth child, which greatly boosted the public and medical acceptance of the anesthetic. 
* **Initial Dominance:** Chloroform quickly superseded ether in popularity in many regions, particularly in the United Kingdom. This was because it did not share the protracted induction, high flammability, and severe postoperative nausea that were commonly seen with diethyl ether.

## Chemical and Physical Properties
* **Halogenation:** Chloroform is an older inhalation agent that is halogenated entirely with chlorine. 
* **Lipid Solubility and Potency:** According to the Meyer-Overton rule, the anesthetic potency of an inhalational agent is directly proportional to its lipid solubility. Chloroform is highly lipid-soluble, which made it a very potent anesthetic agent capable of producing deep surgical anesthesia.
* **Flammability:** Unlike its contemporary agents such as diethyl ether, ethylene, and cyclopropane, chloroform lacked high flammability, which initially made it a very attractive option for surgeons.

## Systemic Effects and Toxicity (Why It Became Obsolete)
Despite its initial popularity, chloroform was eventually abandoned in clinical practice, particularly in North America, in favor of ether and later modern fluorinated agents. It is completely obsolete in modern clinical anesthesia. The primary reasons for its removal from practice were its severe and often fatal systemic toxicities:
* **Cardiovascular Toxicity and Sudden Death:** Chloroform was associated with numerous unexplained intraoperative deaths in otherwise completely healthy patients. It severely sensitized the myocardium, leading to fatal cardiac arrhythmias—primarily *ventricular fibrillation*—resulting in sudden cardiac arrest and death. 
* **Hepatotoxicity:** Extensive and repeated use of chloroform was linked to severe, unpredictable liver damage and hepatotoxicity. 
* **Respiratory Depression:** It caused significant central respiratory depression compared to other available agents at the time. 

## Mnemonic to Remember Chloroform Toxicity
To easily remember why chloroform is no longer used, remember the word **V-FIB** (its most deadly complication):
* **V**ery potent (High lipid solubility).
* **F**atality risk (Unexplained intraoperative deaths).
* **I**nduces Arrhythmias (Sensitizes myocardium to catecholamines).
* **B**ad for Liver (Hepatotoxicity).

## Summary of Chloroform Profile

| Feature | Clinical Details |
| --- | --- |
| **Classification** | • Older, obsolete inhalational anesthetic. <br> • Halogenated entirely with chlorine. |
| **Key Historical Figures** | • *Sir James Simpson:* Introduced for labor analgesia. <br> • *John Snow:* Administered to Queen Victoria. |
| **Historical Advantages over Ether** | • Faster, more pleasant induction. <br> • Lacked severe flammability. <br> • Less postoperative nausea and vomiting. |
| **Primary Toxicities** | • *Cardiac:* Ventricular fibrillation leading to cardiac arrest. <br> • *Hepatic:* Severe hepatotoxicity/liver damage. <br> • *Respiratory:* Respiratory depression. |
| **Current Status** | • Completely obsolete and no longer used in clinical practice. |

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
