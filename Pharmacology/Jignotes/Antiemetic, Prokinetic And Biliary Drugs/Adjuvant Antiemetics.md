---
status: pending
tags: []
subject: Pharmacology
topic: Antiemetic, Prokinetic And Biliary Drugs
up: 818
---

# Adjuvant Antiemetics

Adjuvant antiemetics are drugs that are not primarily classified as antiemetics but are utilized to enhance the efficacy of standard antiemetic regimens or to manage specific forms of nausea and emesis, such as anticipatory vomiting or delayed emesis. They are typically used in combination with primary agents like [[5-HT3 Antagonists as Antiemetic-Prokinetics#5-HT3 Receptor Antagonists|5-HT3 receptor antagonists]] (e.g., [[Ondansetron]]) and [[NK1 receptor antagonists]] (e.g., [[Aprepitant]]) for the management of chemotherapy-induced nausea and vomiting (CINV) and postoperative nausea and vomiting (PONV).

#### 1. [[Glucocorticoids]]
*   **Examples:** [[Dexamethasone]], Methylprednisolone, Betamethasone.
*   **Role in Emesis:** Though their exact antiemetic mechanism is unknown, they are highly effective when used as an adjunct in multi-drug regimens. 
*   **Clinical Utility:** 
    *   Routinely combined with a 5-HT3 receptor antagonist and an NK1 receptor antagonist for highly or moderately emetogenic chemotherapy regimens.
    *   Effective in the prevention of both acute and delayed emesis associated with cancer chemotherapy.
    *   Used frequently for the prevention of postoperative nausea and vomiting (PONV).

#### 2. [[Benzodiazepines]]
*   **Examples:** Lorazepam, [[Barbiturates and Benzodiazepines|Alprazolam]], [[Anticonvulsants|Diazepam]], Midazolam.
*   **Role in Emesis:** These drugs have weak intrinsic antiemetic activity but provide powerful anxiolysis, [[sedation]], and [[anterograde amnesia]].
*   **Clinical Utility:** 
    *   Drugs of choice for the prevention and treatment of anticipatory nausea and vomiting (nausea triggered by the sights, smells, or memory of previous [[Chemotherapy of Multi-bacillary Leprosy|chemotherapy]] treatments).
    *   Often given prior to anesthesia or cancer chemotherapy to reduce patient anxiety.

#### 3. Cannabinoids
*   **Examples:** [[Dronabinol]], Nabilone.
*   **Mechanism:** Act as CB1 receptor agonists in the vomiting center of the medulla and the chemoreceptor trigger zone (CTZ).
*   **Clinical Utility:**
    *   Used for CINV that is refractory to first-line antiemetic agents.
    *   Beneficial for stimulating appetite and treating weight loss/cachexia in patients with [[HIV  AIDS|HIV]]/[[AIDS]].
*   **Adverse Effects:** Can cause significant central and peripheral side effects, including [[Postural Hypotension|hypotension]], [[tachycardia]], bloodshot eyes, dysphoria, and hallucinations.

#### 4. [[Atypical Antipsychotics]]
*   **Examples:** [[Olanzapine]], Amisulpride.
*   **Mechanism:** Olanzapine acts as a multi-receptor antagonist, blocking dopamine receptors (D1-D4) and [[Serotonin#Serotonin Receptors|serotonin receptors]] (5-HT2, 5-HT3), among others.
*   **Clinical Utility:**
    *   **Olanzapine:** Highly effective in preventing delayed emesis when combined with Dexamethasone and a 5-HT3 receptor antagonist. It is increasingly used for refractory non-CINV nausea.
    *   **Amisulpride:** Approved for the prevention and treatment of PONV, either alone or combined with another class of antiemetic.
*   **Adverse Effects:** Sedation, QT prolongation, metabolic side effects, and extrapyramidal symptoms. 

#### 5. [[Butyrophenones]]
*   **Examples:** [[Droperidol]], Haloperidol.
*   **Mechanism:** Block central dopamine D2 receptors in the CTZ.
*   **Clinical Utility:**
    *   **Droperidol:** Administered intravenously at the end of surgery to prevent PONV.
    *   **Haloperidol:** Used as an adjunctive agent for nausea in the palliative care of cancer patients and for the acute treatment of cannabinoid hyperemesis syndrome.
*   **Adverse Effects:** Risk of QT prolongation, sedation, and extrapyramidal symptoms.

#### 6. NK1 Receptor Antagonists
*While sometimes classified as primary antiemetics, they are strictly used adjunctively to boost standard therapies.*
*   **Examples:** Aprepitant (oral), [[Fosaprepitant]] (IV prodrug), Netupitant, Rolapitant.
*   **Mechanism:** Target and block the neurokinin-1 receptor (preventing the binding of substance P) in the CTZ and the [[nucleus of the solitary tract]] (NTS).
*   **Clinical Utility:** Highly effective for the delayed phase of CINV (occurring >24 hours post-chemotherapy). Usually administered in combination with Dexamethasone and a 5-HT3 receptor antagonist.
*   **Drug Interactions:** Aprepitant undergoes hepatic metabolism primarily via CYP3A4 and is both a substrate and inducer/inhibitor of this enzyme, leading to numerous drug-drug interactions.

---

### Summary of Adjuvant Antiemetic Therapy

| Drug Class | Key Examples | Primary Adjunctive Use | Notable Side Effects / Notes |
| :--- | :--- | :--- | :--- |
| **Glucocorticoids** | Dexamethasone, Methylprednisolone | Acute and delayed CINV; PONV | Highly effective combined with 5-HT3 and NK1 antagonists. |
| **Benzodiazepines** | Lorazepam, Alprazolam | Anticipatory CINV | Sedation, amnesia, dependence. |
| **Cannabinoids** | Dronabinol, Nabilone | Refractory CINV; Appetite stimulation | Hypotension, bloodshot eyes, dysphoria. |
| **Atypical Antipsychotics** | Olanzapine | Delayed CINV; Refractory nausea | Sedation, [[metabolic syndrome]], extrapyramidal symptoms. |
| **NK1 Receptor Antagonists** | Aprepitant, Rolapitant | Delayed CINV | Fatigue, hiccups; extensive CYP3A4 interactions. |

---

> [!warning] Diagram Alert
> Flowchart showing the multi-receptor pathways of the vomiting center (CTZ, NTS, Vestibular apparatus, Cortex) and demonstrating how combination therapy with a 5-HT3 antagonist, Corticosteroid, and NK1 antagonist provides synergistic blockade of emetogenic signals.

**Mnemonic to Remember Adjuvant Antiemetics:**
**"C B D - O"** 
*   **C**annabinoids (Dronabinol)
*   **B**enzodiazepines (Lorazepam)
*   **D**examethasone (Glucocorticoids)
*   **O**lanzapine (Atypical Antipsychotics)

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
