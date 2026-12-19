---
status: pending
tags: []
subject: Pharmacology
topic: Antiemetic, Prokinetic And Biliary Drugs
up: 819
---

# Dexamethasone

### Dexamethasone as an Antiemetic

**Dexamethasone** is a highly potent, long-acting glucocorticoid that plays a crucial and widely established role as an antiemetic agent, particularly in the management of chemotherapy-induced nausea and vomiting (CINV) and postoperative nausea and vomiting (PONV).

#### Mechanism of Action
While the exact antiemetic mechanism of dexamethasone is not fully elucidated, it is believed to act via multiple pathways:
*   **Receptor Blockade:** It may decrease the release of [[serotonin]] (5-HT) and [[prostaglandins]] in the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] and the chemoreceptor trigger zone (CTZ).
*   **Anti-inflammatory Action:** Reduces local inflammation and edema in the medulla, which may reduce emetic signaling.
*   **Synergism:** It significantly enhances the efficacy of other antiemetic drugs, particularly [[5-HT3 Antagonists as Antiemetic-Prokinetics#5-HT3 Receptor Antagonists|5-HT3 receptor antagonists]] (e.g., [[ondansetron]]) and neurokinin-1 (NK1) receptor antagonists (e.g., [[aprepitant]]).

> [!warning] Diagram Alert
> Flowchart illustrating the central and peripheral emetic pathways and the synergistic blockade points of dexamethasone combined with 5-HT3 and NK1 antagonists

#### Clinical Indications in Emesis

**1. Chemotherapy-Induced Nausea and Vomiting (CINV)**
Dexamethasone is a cornerstone in preventing both acute and delayed phases of CINV. It is frequently used as part of a multi-drug antiemetic regimen tailored to the emetogenic risk of the specific [[Chemotherapy of Multi-bacillary Leprosy|chemotherapy]] protocol.

*   **Acute emesis:** Occurs within the first 24 hours after chemotherapy. Dexamethasone is given as a prophylactic premedication.
*   **Delayed emesis:** Occurs between 24 hours to several days post-chemotherapy. Dexamethasone is highly effective for preventing delayed emesis, especially when combined with other agents like aprepitant or [[olanzapine]].

**2. Adjunct Therapy**
In palliative care or specific refractory cases, dexamethasone may be combined with cannabinoids (e.g., [[dronabinol]], nabilone) or phenothiazines to optimize nausea control.

#### Treatment Regimens for CINV

The inclusion of dexamethasone depends heavily on the emetogenic potential of the administered antineoplastic agents. 

| Emetogenic Risk | Acute Emesis Prophylaxis (Day 1) | Delayed Emesis Prophylaxis (Days 2–4) |
| :--- | :--- | :--- |
| **High Risk** | Aprepitant + **Dexamethasone** + 5-HT3 antagonist + olanzapine | Aprepitant (Days 2-3) ± **Dexamethasone** (Days 2-4) + olanzapine (Days 2-4) |
| **Moderate Risk** | **Dexamethasone** + 5-HT3 antagonist ± olanzapine ± aprepitant | **Dexamethasone** (Days 2-4) OR Aprepitant (Days 2-3) ± **Dexamethasone** (Days 2-4) |
| **Low Risk** | **Dexamethasone** OR 5-HT3 antagonist OR [[prochlorperazine]] | Not routinely required; occasionally **dexamethasone** if needed |

#### Adverse Effects
When used as a short-course antiemetic regimen during chemotherapy, the adverse effects of dexamethasone are generally well tolerated compared to chronic use, but may include:
*   [[Diabetes Mellitus|Hyperglycemia]] (requires monitoring in diabetes mellitus patients)
*   Insomnia and agitation
*   Dyspepsia and peptic ulceration (when combined with NSAIDs)
*   [[Immunosuppression]] (with prolonged use)
*   Perineal pruritus/burning sensation (if given via rapid intravenous push)

#### Easy to Remember Mnemonic

To remember the role of Dexamethasone in CINV, use the acronym **DEXA**:
*   **D**elayed emesis prevention (drug of choice for days 2-4)
*   **E**nhances efficacy of 5-HT3 antagonists
*   **X**tra severe cases (High-emetogenic risk) require it in a 4-drug combo
*   **A**djuvant therapy (rarely used alone for severe emesis)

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
