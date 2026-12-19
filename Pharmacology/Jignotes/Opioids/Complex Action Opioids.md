---
status: pending
tags: []
subject: Pharmacology
topic: Opioids
up: 543
---

# Complex Action Opioids

### Mixed Agonist-Antagonists and Partial Agonists

These drugs interact with multiple [[opioid receptors]] (typically mu receptors, kappa receptors, and delta receptors), exhibiting varying degrees of agonistic and antagonistic activities. A hallmark of this class is that they demonstrate a **ceiling effect** for both [[analgesia]] and respiratory depression. They can also precipitate opioid withdrawal in patients who are physically dependent on full mu agonists.

*   **[[Buprenorphine]]**
    *   **Mechanism of Action:** Partial agonist at the mu receptor and an antagonist at the kappa receptor.
    *   **Pharmacokinetics:** Highly lipophilic with a long terminal half-life. It dissociates very slowly from mu receptors, which leads to a prolonged duration of action and makes its respiratory depression difficult to fully reverse with standard doses of [[naloxone]].
    *   **Clinical Uses:** Used for analgesia and extensively for the maintenance and detoxification treatment of opioid use disorder. For addiction management, it is frequently formulated as a sublingual film in combination with naloxone (an opioid antagonist with poor oral bioavailability) to deter intravenous abuse.
    *   **Adverse Effects:** Can cause typical opioid side effects like nausea and dizziness. Exhibits a ceiling effect on respiratory depression.

*   **[[Pentazocine]]**
    *   **Mechanism of Action:** Agonist at the kappa receptor and a weak antagonist or partial agonist at the mu receptor.
    *   **Clinical Uses:** Relief of moderate pain.
    *   **Adverse Effects:** Uniquely causes sympathetic stimulation, leading to an increase in heart rate and [[blood pressure]]. At higher doses, kappa receptor activation can induce intense psychotomimetic effects, including dysphoria, hallucinations, and racing thoughts.

*   **[[Nalbuphine]]**
    *   **Mechanism of Action:** Agonist at the kappa receptor and an antagonist at the mu receptor.
    *   **Clinical Uses:** Management of moderate to severe pain.
    *   **Adverse Effects:** Exhibits a ceiling effect for respiratory depression and analgesia. Unlike pentazocine, it does *not* significantly increase cardiac work, [[cardiac index]], or blood pressure, making it a safer option for patients with coronary artery disease or [[Myocardial Infarction)|myocardial infarction]]. [[Sedation]] and sweating are the most common side effects.

*   **[[Butorphanol]]**
    *   **Mechanism of Action:** Agonist at the kappa receptor and an antagonist at the mu receptor.
    *   **Clinical Uses:** Analgesia, available in parenteral and intranasal formulations.
    *   **Adverse Effects:** Prominent sedation is a major side effect. Similar to pentazocine, it can elevate pulmonary arterial pressure and cardiac work.

### Centrally Acting Analgesics with Dual Mechanisms

These atypical opioids combine weak opioid receptor agonism with the inhibition of monoamine reuptake in the [[central nervous system]]. They are particularly effective for treating complex pain syndromes, such as neuropathic pain, which may not respond adequately to traditional opioids alone.

*   **[[Tramadol]]**
    *   **Mechanism of Action:** Weak agonist at the mu receptor combined with the inhibition of neuronal reuptake of [[norepinephrine]] (NE) and [[serotonin]] (5-HT). 
    *   **Clinical Uses:** Management of mild to moderate nociceptive pain and neuropathic pain.
    *   **Adverse Effects:** Decreases the seizure threshold, increasing the risk of convulsions. It is strictly contraindicated in patients taking monoamine oxidase inhibitors (MAOIs) or [[selective serotonin reuptake inhibitors]] (SSRIs) due to the high risk of precipitating potentially fatal serotonin syndrome.
    *   *Mnemonic for Tramadol's action:* **TRAM**adol = **T**ramples **R**euptake of **A**mines & **M**u agonist.

*   **[[Tapentadol]]**
    *   **Mechanism of Action:** Moderate agonist at the mu receptor and an inhibitor of norepinephrine reuptake.
    *   **Clinical Uses:** Management of moderate to severe pain, effectively covering both nociceptive pain and neuropathic pain pathways.
    *   **Adverse Effects:** Shares a similar profile to tramadol but is generally associated with a lower incidence of severe nausea and vomiting.

### Summary of Complex Action Opioids

| Drug | Primary Receptor Profile | Notable Clinical Features & Adverse Effects |
| :--- | :--- | :--- |
| **Buprenorphine** | Partial mu agonist, kappa antagonist | Long-acting; used in opioid use disorder; ceiling effect on respiratory depression; hard to reverse with naloxone. |
| **Pentazocine** | Kappa agonist, weak mu antagonist/partial agonist | Causes sympathetic stimulation (elevates blood pressure/heart rate); high doses cause psychotomimetic effects. |
| **Nalbuphine** | Kappa agonist, mu antagonist | Stable cardiovascular profile; safer for [[ischemic heart disease]]; ceiling effect on respiration. |
| **Butorphanol** | Kappa agonist, mu antagonist | Prominent sedation; increases cardiac work. |
| **Tramadol** | Weak mu agonist, serotonin reuptake inhibitor, norepinephrine reuptake inhibitor | Useful for neuropathic pain; lowers seizure threshold; risk of serotonin syndrome. |
| **Tapentadol** | Mu agonist, norepinephrine reuptake inhibitor | Effective for both nociceptive pain and neuropathic pain; less gastrointestinal upset than tramadol. |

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
