---
status: pending
tags: []
subject: Pharmacology
topic: Antiemetic, Prokinetic And Biliary Drugs
up: 798
---
# D2 Blockers - Neuroleptics

### D2 Blockers - Neuroleptics as Antiemetics

Neuroleptics (also known as antipsychotic agents) are a class of drugs that exert potent antiemetic effects, primarily used at doses much lower than those required for the management of psychosis. With the advent of newer antiemetics like 5-HT3 antagonists, the routine use of neuroleptics for vomiting has declined, but they remain valuable in specific clinical scenarios.

> [!warning] Diagram Alert
> Flowchart illustrating the mechanism of action of D2 blockers antagonizing dopamine receptors in the chemoreceptor trigger zone (CTZ) leading to the inhibition of the vomiting center in the medulla

#### Mechanism of Action
*   **Target Site:** These agents primarily act by blocking D2 receptors located in the chemoreceptor trigger zone (CTZ). 
*   **Location Advantage:** The CTZ is situated in the area postrema on the floor of the fourth ventricle and lacks a protective Blood-Brain Barrier, allowing blood-borne drugs and toxins to directly stimulate it. By antagonizing [[Dopamine Precursor - Levodopa|dopamine]] at this site, neuroleptics prevent the CTZ from sending excitatory signals to the central emesis center in the medulla oblongata.

#### Clinical Indications
*   **Effective for:** Controlling a wide range of drug-induced and disease-induced vomiting. 
*   **Ineffective for:** [[Motion sickness]]. The dopaminergic pathway through the CTZ is not involved in the pathogenesis of motion sickness (which is primarily mediated by vestibular pathways).
*   **Contraindications:** Though effective, these drugs should *not* be used to treat morning sickness associated with pregnancy. Furthermore, they should generally be avoided until the underlying cause of the vomiting has been identified.

#### Important Drugs and Clinical Applications

**1. Phenothiazines**
*   **[[Prochlorperazine]]:** A widely used antiemetic that is highly effective for general vomiting and specifically beneficial in patients experiencing [[vertigo]] associated with vomiting. 

**2. Butyrophenones**
*   **[[Droperidol]]:** Frequently utilized for the prevention of postoperative nausea and vomiting (PONV). It is typically administered at the end of a surgical procedure.
*   **Haloperidol:** Used as an adjunctive antiemetic in [[Ovarian Cancer#Palliative Care|palliative care]] for cancer patients. It is also utilized off-label for the acute management of cannabinoid hyperemesis syndrome.

**3. Atypical Antipsychotics**
*   **[[Olanzapine]]:** Acts as an antagonist at both dopamine receptors (D1-D4) and 5-HT2 receptors. It is highly effective for preventing delayed chemotherapy-induced nausea and vomiting and is also used for refractory non-chemotherapy-induced vomiting. 
*   **Amisulpride:** A benzamide derivative approved specifically for the prevention and treatment of PONV, either as monotherapy or in combination with antiemetics of different classes. 

**4. Prokinetic D2 Antagonists**
*   **[[Metoclopramide]]:** A substituted benzamide with both prokinetic and D2-blocking antiemetic properties, particularly useful for delayed emesis.
*   **[[Domperidone]]:** A peripherally acting D2 antagonist that crosses the blood-brain barrier poorly. This unique pharmacokinetic property allows it to access the CTZ to prevent vomiting without causing central side effects. It is specifically used to prevent nausea induced by dopamine agonists (like apomorphine or levodopa) in patients being treated for [[Parkinson's disease]].

#### Summary of Dosages

| Drug | Typical Route & Dose | Primary Antiemetic Indication |
| :--- | :--- | :--- |
| **Prochlorperazine** | 5–25 mg (Oral); 10-20 mg (IV) | Vomiting associated with vertigo; general emesis |
| **Droperidol** | 0.625–1.25 mg (IV) | Prevention of PONV |
| **Haloperidol** | 0.5–5.0 mg (IV/IM/Oral) | Palliative care; Cannabinoid hyperemesis syndrome |
| **Amisulpride** | 5 mg (IV) for prevention; 10 mg (IV) for treatment | PONV |
| **Olanzapine** | 5–10 mg (Oral) | Delayed chemotherapy-induced emesis; refractory emesis |

#### Adverse Effects
Because these drugs interfere with central dopamine and serotonin pathways, they carry a risk of significant systemic toxicities. 

*   **[[Sedation]]** and lethargy.
*   **Extrapyramidal symptoms (EPS):** Such as acute [[dystonia]], akathisia, and drug-induced parkinsonism.
*   **Cardiovascular Effects:** Hypotension and dangerous QT prolongation. *Caution: Avoid in patients with preexisting arrhythmias, electrolyte abnormalities, or those taking other QT-prolonging drugs like [[ondansetron]]*.
*   **Neuroleptic malignant syndrome (NMS):** A rare but potentially fatal complication characterized by muscle rigidity, fever, and autonomic instability.

> **Mnemonic for Adverse Effects of D2 Blockers:**
> **S-E-Q-H-N**
> *   **S**edation
> *   **E**xtrapyramidal symptoms
> *   **Q**T prolongation
> *   **H**ypotension
> *   **N**euroleptic malignant syndrome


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
