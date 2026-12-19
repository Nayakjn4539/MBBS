---
status: pending
tags: []
subject: Pharmacology
topic: Opioids
up: 546
---

# Butorphanol

### Classification
Butorphanol is a synthetic opioid analgesic classified as a **mixed agonist-antagonist**. It shares a similar pharmacological profile with other mixed agents in this class, such as [[pentazocine]] and [[nalbuphine]].

### Mechanism of Action
Butorphanol exerts its physiological effects by acting selectively on different subtypes of the [[opioid receptors]] within the [[central nervous system]]:
*   **Kappa opioid receptor (\(\kappa\))**: Acts as a primary **full agonist**. Activation of this receptor provides the primary [[analgesia]] but is also responsible for prominent sedative and psychotomimetic side effects.
*   **Mu opioid receptor (\(\mu\))**: Acts as a **partial agonist** or **weak antagonist**. Due to its antagonistic properties at this receptor, it can precipitate an opioid withdrawal syndrome if administered to patients who are physically dependent on full mu receptor agonists (such as [[morphine]] or [[methadone]]).

> [!warning] Diagram Alert
> flowchart showing butorphanol binding as an agonist to kappa receptors leading to analgesia and dysphoria, and simultaneously binding to mu receptors to competitively block full opioid agonists

### Pharmacokinetics
*   **Routes of Administration**: It is primarily administered parenterally (**intravenous** or **intramuscular**). A highly effective **intranasal formulation** is also available and widely used.
*   **Half-life**: The plasma half-life (\(t_{1/2}\)) is approximately **3 hours**.
*   **Potency**: A parenteral dose of 2 to 3 mg of butorphanol produces analgesia and respiratory depression approximately equivalent to 10 mg of morphine or 80 to 100 mg of meperidine.

### Clinical Uses
| Indication | Description | Route of Administration |
| :--- | :--- | :--- |
| **Acute Pain** | Effective for the management of moderate to severe acute pain, particularly postoperative pain. | Intravenous, Intramuscular |
| **[[Migraine]]** | The nasal spray formulation provides rapid absorption and is highly effective for the abortive relief of severe migraine headache. | Intranasal |
| **Labor pain** | Can be utilized for systemic analgesia during active labor, providing maternal relief without significantly delaying the birth process. | Intravenous, Intramuscular |

### Adverse Effects
Butorphanol shares standard opioid adverse effects but exhibits unique characteristics driven by its specific receptor affinity:
*   **Central Nervous System**: 
    *   *Sedation*: Drowsiness is a very prominent side effect (frequently producing more sedation than morphine).
    *   *Psychotomimetic effects*: Feelings of floating, dysphoria, nightmares, and hallucinations can occur due to kappa receptor activation. The incidence is lower than with equianalgesic doses of pentazocine, but the effects are qualitatively similar.
    *   *Dizziness and weakness*.
*   **Cardiovascular System**: 
    *   Unlike typical mu receptor agonists, analgesic doses of butorphanol cause an **increase in pulmonary arterial pressure** and **increase the overall work of the heart**.
    *   Systemic arterial pressure may be slightly decreased.
*   **Respiratory**: Produces respiratory depression; however, like other mixed agonist-antagonists, it exhibits a **ceiling effect** (escalating the dose beyond a certain point does not proportionally increase the degree of respiratory depression).
*   **Gastrointestinal**: Nausea and vomiting.
*   **Dependence**: Prolonged administration can lead to physical dependence, producing a withdrawal syndrome upon abrupt discontinuation.

### Contraindications and Precautions
*   **Concurrent use with full opioid agonists**: Should **not** be used in combination with higher-efficacy mu receptor agonists. Its partial agonist/antagonist nature will block the analgesic effects of the full agonist and rapidly precipitate opioid withdrawal.
*   **Cardiovascular Disease**: Due to its propensity to increase cardiac work and pulmonary arterial pressure, it is considered **less useful** and should generally be avoided in patients suffering from [[Heart failure|congestive heart failure]] or acute [[Myocardial Infarction)\|myocardial infarction]].

### Mnemonic
To recall the distinct features of this drug, use **"BUT"** for **Butorphanol**:
*   **B**alanced receptors: Acts as an agonist at the kappa receptor and an antagonist/partial agonist at the mu receptor.
*   **U**nsuitable for heart patients: Increases cardiac work and pulmonary arterial pressure.
*   **T**ransnasal route: Available as a nasal spray, making it excellent for severe migraine.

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
