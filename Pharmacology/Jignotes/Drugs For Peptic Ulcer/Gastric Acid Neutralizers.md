---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Peptic Ulcer
up: 772
---

# Gastric Acid Neutralizers

### Gastric Acid Neutralizers (Antacids)

Gastric acid neutralizers, commonly known as antacids, are a class of drugs utilized primarily for the symptomatic relief of acid-peptic disorders. They act chemically rather than at the receptor level to manage the acidic environment of the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]]. 

#### Mechanism of Action
*   **Direct Neutralization:** Antacids are basic substances that chemically neutralize the existing gastric acid (hydrochloric acid or HCl) already present in the stomach. 
*   **Pepsin Inhibition:** By neutralizing acid, they raise the gastric pH above 4. This indirectly reduces peptic activity because the proteolytic enzyme [[pepsin]] is active only at a pH below 4.
*   *Important Note:* They **do not** decrease or inhibit acid secretion from the [[parietal cells]].

#### Pharmacokinetics and Efficacy Profile
*   **Onset and Duration:** They provide rapid relief of symptoms (within minutes) but have a very short-lived duration of action, typically lasting only 30 to 60 minutes when taken on an empty stomach.
*   **Rebound Effect:** Because the gastric pH rises above 5, patients can experience rebound hyperacidity secondary to elevated [[gastrin]] levels.

> [!warning] Diagram Alert
> Flowchart demonstrating the mechanism of antacids chemically neutralizing gastric HCl and the differing bowel effects of Aluminum versus Magnesium salts

### Classification of Antacids

Antacids are broadly classified based on their absorption profile into systemic and non-systemic agents.

#### 1. Systemic Antacids
These agents are absorbed into the systemic circulation and can cause systemic acid-base alterations.
*   **[[Sodium bicarbonate]] (NaHCO3):** Reacts with HCl to form CO2 and NaCl. 
    *   *Adverse Effects:* Produces transient [[metabolic alkalosis]] and delivers a significant sodium load (which is dangerous for patients on sodium-restricted diets, such as those with [[Systemic hypertension\|hypertension]] or [[Heart failure|congestive heart failure]]). The generation of CO2 can cause eructation (belching) and rebound hyperacidity. Due to these risks, it is generally not recommended for routine ulcer therapy.
    *   *Specific Uses:* Used for short periods for hyperacidity, to alkalinize the urine in the treatment of acidic drug poisoning, and to treat [[metabolic acidosis]].
*   **[[Sodium citrate]]:** Another systemically absorbed agent used similarly to sodium bicarbonate.

#### 2. Non-Systemic Antacids
These agents are poorly absorbed, acting locally within the gut without significantly altering the systemic acid-base balance.
*   **[[Calcium carbonate]] (CaCO3):** Reacts with gastric HCl to form CO2 and CaCl2. It is a potent neutralizer but can cause acid rebound.
*   **Aluminum hydroxide (Al(OH)3):** A slow-acting neutralizer. 
    *   *Adverse Effect:* Causes dose-dependent [[constipation]].
*   **[[Magnesium hydroxide]] (Mg(OH)2):** A fast-acting neutralizer.
    *   *Adverse Effect:* Causes osmotic [[Epidemiology & control of acute diarrheal disease|diarrhea]].
*   **[[Magnesium trisilicate]]:** Another non-systemic magnesium salt.

### Combination Therapy and Additives

| Additive/Combination | Primary Rationale and Pharmacological Benefit |
| :--- | :--- |
| **Aluminum + [[Magnesium]] Mixtures** | Combined to balance the opposing bowel effects. Magnesium salts cause diarrhea, while Aluminum salts cause constipation. Mixing them preserves normal bowel function. |
| **Simethicone / Methylpolysiloxane** | Functions as an anti-foaming agent to relieve bloating and flatulence by reducing the surface tension of gas bubbles. |
| **Alginates / Sodium alginate** | Increases the viscosity of gastric contents, forming a thick, frothy layer (a "raft") that floats on top of the stomach contents. This physical barrier prevents the contact of acidic contents with the esophageal mucosa. |

> **Mnemonic for Antacid Side Effects:**
> *   **Al**uminum = **Al**l backed up (Constipation)
> *   **Mag**nesium = **Mag**num flow (Diarrhea)

### Therapeutic Uses

*   **[[Peptic Ulcer Disease]] (PUD):** While they can produce the healing of [[duodenal ulcers]] if given in sufficient quantity for an extended duration, they are far less effective for gastric ulcers. They have largely been superseded by [[Proton Pump Inhibitors]] (PPIs) and H2 receptor blockers for curative therapy, but remain useful for rapid symptomatic relief.
*   **[[Gastro-oesophageal reflux Disease|Gastroesophageal Reflux Disease]] (GERD):** Their use is limited to the occasional and rapid relief of heartburn. They are strictly symptomatic treatments and are not employed for the healing of [[esophagitis]].

### Important Drug Interactions

Antacids frequently interact with other medications, primarily by altering gastric pH or by forming insoluble complexes (chelation) that prevent drug absorption in the gut.
*   **Antimicrobial Agents:** Aluminum and magnesium antacids significantly interfere with the gastrointestinal absorption of [[Fluroquinolones|fluoroquinolones]] (e.g., [[ciprofloxacin]]) and [[tetracyclines]].
*   **Dosing Administration Spacing:** To prevent absorption interactions, other oral drugs should generally be administered at least 2 hours before the ingestion of antacids.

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
