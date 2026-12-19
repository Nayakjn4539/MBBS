---
status: pending
tags: []
subject: Pharmacology
topic: Local Anesthetics
up: 373
---

# Surface Anesthetics - Insoluble

### Insoluble Surface Anesthetics 

Surface anesthetics with very low aqueous solubility represent a unique class of local anesthetics that are applied topically to provide sustained relief. Due to their chemical properties, they are absorbed extremely slowly from mucous membranes and abraded skin, which results in prolonged local action and a dramatically reduced risk of systemic toxicity. 

> [!warning] Diagram Alert
> flowchart showing the lack of systemic absorption of insoluble surface anesthetics leading to prolonged local action and low systemic toxicity

#### General Pharmacological Properties
*   **Chemistry:** Many insoluble surface anesthetics are esters of para-aminobenzoic acid (PABA) that specifically lack the terminal amino group typically found in other conventional local anesthetics.
*   **Pharmacokinetics:** The extremely poor water solubility prevents rapid diffusion into the systemic circulation. 
*   **Clinical Advantage:** They can be safely applied directly to wounds, ulcerated surfaces, and inflamed tissues where they remain localized for extended periods, providing long-lasting surface anesthesia without causing classic local anesthetic toxicity.

#### Major Insoluble Surface Anesthetics

**1. Benzocaine and Butylaminobenzoate (Butamben)**
*   **Mechanism & Features:** Both agents are PABA derivatives with very low solubility. Because they are slowly released at the application site, they produce long-lasting numbness.
*   **Clinical Uses:**
    *   *Oral cavity:* Formulated as lozenges for the symptomatic relief of stomatitis and sore throat.
    *   *Skin and Wounds:* Used as a dusting powder, cream, or ointment (usually 1-5% concentration) to dress painful skin ulcers, [[burns]], and itching dermatoses.
    *   *Anorectal conditions:* Used as suppositories or ointments for anorectal lesions, [[anal fissure]], and painful [[hemorrhoids]].
*   **Adverse Effects:** Systemic absorption is rare but can occur if applied excessively. When absorbed, Benzocaine has a well-documented risk of causing [[methemoglobinemia]].
*   **Drug Interactions:** Being PABA derivatives, they can competitively antagonize the local antibacterial action of [[sulfonamides]].

**2. Oxethazaine**
*   **Mechanism & Features:** A highly potent topical anesthetic that possesses the unique chemical property of ionizing to a very small extent, even at extremely low pH values. 
*   **Clinical Uses:** Because it remains largely unionized in highly acidic environments, it is uniquely capable of anesthetizing the gastric mucosa. It is typically swallowed in combination with antacids (e.g., alumina gel, [[magnesium hydroxide]]) to provide symptomatic relief for [[gastritis]], drug-induced gastric irritation, [[Gastro-oesophageal reflux Disease|gastroesophageal reflux disease]] (GERD), and heartburn of pregnancy.
*   **Adverse Effects:** If the daily dose exceeds 100 mg, it may produce central nervous system side effects such as dizziness and drowsiness.

#### Summary of Clinical Formulations and Uses

| Drug | Formulation Types | Primary Clinical Indications | Notable Risks / Interactions |
| :--- | :--- | :--- | :--- |
| **Benzocaine** | Lozenges, dusting powder, ointment, suppository | Stomatitis, sore throat, skin ulcers, burns, hemorrhoids | Methemoglobinemia; antagonizes sulfonamides |
| **Butylaminobenzoate** | Dusting powder, ointment, cream | Wounds, ulcerated surfaces, anal fissure | Antagonizes sulfonamides |
| **Oxethazaine** | Oral suspension (with antacids) | Gastritis, [[peptic ulcer disease]], gastroesophageal reflux disease | Dizziness and drowsiness at high doses (>100 mg/day) |

> **Mnemonic for Insoluble Surface Anesthetics:**
> **BOB** stays on the surface because he can't dissolve!
> *   **B** - Benzocaine
> *   **O** - Oxethazaine
> *   **B** - Butylaminobenzoate (Butamben)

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
