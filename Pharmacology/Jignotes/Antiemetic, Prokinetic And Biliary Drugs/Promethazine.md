---
status: pending
tags: []
subject: Pharmacology
topic: Antiemetic, Prokinetic And Biliary Drugs
up: 793
---

# Promethazine

Promethazine is a highly potent first-generation antihistamine belonging to the phenothiazine chemical class. In the context of gastrointestinal pharmacology, it is primarily utilized for its robust antiemetic properties and its ability to prevent and treat various forms of nausea and vomiting. 

> [!warning] Diagram Alert
> Flowchart demonstrating the site of action of promethazine on the vestibular pathway and the chemoreceptor trigger zone in the medulla

#### Mechanism of Action
The therapeutic efficacy of promethazine is derived from a multi-receptor blockade profile:
*   **H1-receptor antagonism:** Blocks central histamine H1 receptors, which is primarily responsible for its effectiveness against [[motion sickness]].
*   **Central anticholinergic activity:** Blocks [[muscarinic receptors]] in the [[vestibular apparatus]] and vomiting center, contributing to both antiemetic effects and the prevention of extrapyramidal symptoms (EPS). 
*   **Weak antidopaminergic action:** Provides weak blockade of D2 receptors in the chemoreceptor trigger zone (CTZ). 
*   **CNS depression:** Causes significant generalized depression of the [[central nervous system]], leading to marked [[sedation]].

#### Pharmacokinetics and Dosing
*   **Duration of Action:** Protects against motion sickness and emesis for 4 to 6 hours.
*   **Dosage:** The typical adult single dose ranges from 12.5 mg to 50 mg.
*   **Routes of Administration:** Available in oral (O), liquid (L), injectable (I), and suppository (S) formulations. 

#### Clinical Indications
| Indication | Pharmacological Rationale |
| :--- | :--- |
| **Motion Sickness** | Affords excellent protection for 4–6 hours by blocking histaminergic and cholinergic signals from the vestibular system. |
| **Chemotherapy-Induced Nausea and Vomiting (CINV)** | Often used in combination with other antiemetics (like 5-HT3 antagonists) to suppress complex emetogenic signals. |
| **Preanesthetic Medication** | Utilized prior to surgery to leverage its combined sedation, anticholinergic properties (reducing secretions), and antiemetic properties. |
| **Drug-Induced Extrapyramidal Symptoms** | Due to its central anticholinergic action, it can successfully block the extrapyramidal side effects of prokinetic drugs like [[metoclopramide]] while simultaneously supplementing its antiemetic action. |
| **Allergic Responses & Pruritus** | Effective in treating severe itching and allergic symptoms via its peripheral H1-receptor blockade. |

#### Adverse Effects and Contraindications
Due to its broad receptor-binding profile, promethazine is associated with several notable side effects:
*   **Sedation and Drowsiness:** Very common. Patients must be explicitly counseled that driving or operating heavy machinery is highly inadvisable after taking this medication. 
*   **Anticholinergic Effects:** Frequently causes dryness of mouth, blurred vision, and urinary retention. 
*   **Respiratory Depression:** Carries a severe risk of fatal respiratory depression in pediatric patients, especially those under 2 years of age. 
*   **Neurological Risks:** It has the potential to lower the seizure threshold, necessitating extreme caution in patients with underlying [[epilepsy]] or seizure disorders.
*   **Other Effects:** May cause [[Postural Hypotension|hypotension]] and possesses intrinsic local anesthetic activity. 

#### Mnemonic for Promethazine
To remember the key clinical features and risks associated with Promethazine, use the mnemonic **PROM**:
*   **P**reanesthetic medication & **P**ruritus relief
*   **R**espiratory depression risk (Fatal in children < 2 years!)
*   **O**ndansetron adjunct (Used together in CINV) & offsets **O**ther drugs' EPS (like metoclopramide)
*   **M**otion sickness treatment & **M**outh dryness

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
