---
status: pending
tags: []
subject: Pharmacology
topic: Antianxiety Drugs
up: 527
---

# Beta Blockers as Antianxiety Drugs

**Overview and Mechanism of Action**
While beta blockers are conventionally classified as cardiovascular drugs, they play a highly specific and effective role in the management of anxiety disorders. Unlike classical antianxiety drugs such as [[benzodiazepines]] or SSRIs, beta-adrenergic antagonists do not act primarily on the central emotional or psychological components of anxiety. Instead, they function by blunting the peripheral [[Autonomic Nervous System|sympathetic nervous system]] overactivity that accompanies anxiety states. 

*   **Target Symptoms:** Beta blockers specifically decrease the autonomic symptoms and somatic manifestations of anxiety, which include tremors, palpitations, [[Systemic hypertension|hypertension]], and exaggerated [[Sweating Mechanism\|sweating]].

**Clinical Indications**
*   **Performance Anxiety:** Because they target the physical manifestations of the "fight or flight" response, beta blockers are highly indicated for situations that induce acute, situational anxiety, such as public speaking, examinations, and stage performance.
*   **Adjuvant Therapy:** In patients suffering from severe anxiety states with prominent autonomic features, beta blockers can be effectively prescribed as [[adjuvants]] alongside primary anxiolytics like benzodiazepines.

**Key Pharmacological Agents**
*   **Propranolol:** This is the prototypical and most commonly prescribed beta blocker for this indication. It possesses high lipophilicity, which allows it to cross the Blood-Brain Barrier to some extent, though its primary anxiolytic benefit remains peripheral.
*   **Nadolol:** Another agent with notable lipophilicity that is occasionally utilized off-label for the management of performance anxiety.

> [!warning] Diagram Alert
> flowchart showing the stress trigger leading to sympathetic nervous system activation, epinephrine/norepinephrine release, resulting in somatic symptoms (tremors, palpitations), and the exact blockade point of beta blockers at peripheral beta receptors

**Limitations and Adverse Effects**
The utility of beta blockers as anxiolytics is restricted largely by their intrinsic cardiovascular actions and potential side effects:
*   **Hypotension:** A significant and dose-limiting adverse effect that restricts their widespread use in normotensive psychiatric patients.
*   **Cardiopulmonary Effects:** Since these agents act on the [[Omega-3 Fatty Acid#Cardiovascular System|cardiovascular system]] and [[Examination of the Newborn#Respiratory System|respiratory system]], their use must be carefully evaluated to avoid inducing excessive [[bradycardia]] or precipitating bronchospasm in susceptible individuals (especially with non-selective agents like propranolol).

### Summary Table: Beta Blockers in Anxiety Management

| Feature | Description |
| :--- | :--- |
| **Primary Agents** | Propranolol, Nadolol |
| **Primary Mechanism** | Blockade of peripheral beta-adrenergic receptors |
| **Symptoms Relieved** | Tremors, palpitations, hypertension, sweating (somatic symptoms) |
| **Symptoms NOT Relieved** | Internal psychological worry, emotional apprehension |
| **Best Clinical Scenario** | Performance anxiety (e.g., stage fright, public speaking) |
| **Major Limiting Side Effect** | Hypotension |

**Mnemonic**
To remember the specific role of Beta Blockers in anxiety, remember they target the **"BETA"** symptoms:
*   **B** - **B**locks autonomic symptoms / somatic signs (not the psychological worry).
*   **E** - **E**xcellent for Exam anxiety or Performance anxiety.
*   **T** - **T**remors and [[Tachycardia]] (palpitations) are reversed.
*   **A** - **A**djuvant therapy to benzodiazepines.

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
