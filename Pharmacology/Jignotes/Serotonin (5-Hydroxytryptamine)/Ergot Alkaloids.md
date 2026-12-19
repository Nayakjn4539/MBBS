---
status: pending
tags: []
subject: Pharmacology
topic: Serotonin (5-Hydroxytryptamine)
up: 137
---

# Ergot Alkaloids

### Origin and Chemistry
Ergot is the dried sclerotium of the fungus *Claviceps purpurea*, which grows as a parasite on the rye plant. The active constituents are potent bioactive compounds known as ergot alkaloids. 

### Mechanism of Action and Receptor Affinity
The actions of ergot alkaloids are highly complex due to their structural similarities to several endogenous neurotransmitters. They interact with multiple neurotransmitter receptors, acting as either partial agonists, full agonists, or antagonists.

*   **5-HT receptors (Serotonin):** Bind prominently to 5-HT1 receptors and 5-HT2 receptors.
*   **Alpha-adrenergic receptors:** Exhibit partial agonistic and antagonistic activity.
*   **Dopamine receptors:** Particularly act as agonists at D2 receptors.

> [!warning] Diagram Alert
> Flowchart depicting the structural similarity of ergot alkaloids to serotonin, dopamine, and noradrenaline, and their corresponding receptor binding sites

### Pharmacokinetics
*   **Absorption:** Oral bioavailability of amino acid ergot alkaloids and their hydrogenated derivatives is extremely poor (<1%) due to slow, incomplete absorption and extensive first-pass metabolism. Bioavailability is slightly better via sublingual or rectal routes.
*   **Distribution:** They effectively cross the Blood-Brain Barrier. Ergotamine gets heavily sequestered in tissues, leading to prolonged pharmacological actions despite a short plasma half-life of approximately 2 hours. The plasma half-life of methylergonovine is between 0.5 and 2 hours.
*   **Metabolism & Excretion:** Extensively metabolized in the liver and primarily excreted via the [[bile]].

### Individual Drugs and Pharmacological Profiles

#### 1. Ergotamine and Dihydroergotamine (DHE)
*   **Ergotamine:** Acts as a partial agonist and antagonist at alpha-adrenergic receptors and all subtypes of 5-HT1 receptors and 5-HT2 receptors. It does not interact significantly with 5-HT3 receptors or dopamine receptors. It causes sustained vasoconstriction due to a very slow dissociation from receptors. It is a potent emetic (via the chemoreceptor trigger zone or CTZ) and a moderately potent oxytocic agent. 
*   **Dihydroergotamine (DHE):** A semisynthetic derivative of ergotamine. Hydrogenation reduces its serotonergic and alpha-adrenergic agonistic actions but enhances its alpha-receptor blocking property. Consequently, DHE is a less potent vasoconstrictor (primarily constricting capacitance vessels), a weaker emetic, and a weaker oxytocic. 

#### 2. Ergometrine (Ergonovine) and Methylergonovine
*   These are amine ergot alkaloids with very weak agonistic and practically no antagonistic action on alpha-adrenergic receptors, meaning vasoconstriction is clinically insignificant.
*   They exert a powerful uterotonic effect due to partial agonism at 5-HT2 receptors in the myometrium.
*   They act as weak [[dopaminergic agonists]] on pituitary lactotropes and the CTZ, with low emetic potential.

#### 3. Bromocriptine
*   A synthetic derivative that acts as a relatively selective dopamine D2 agonist.
*   It has prominent actions on pituitary lactotropes (inhibiting prolactin release), the corpus striatum (anti-parkinsonian effect), and the CTZ (emetic effect). 
*   It lacks significant anti-5-HT or alpha-blocking actions and is not an oxytocic.

#### 4. Dihydroergotoxine (Codergocrine)
*   A hydrogenated mixture of the ergotoxine group. It is a more potent alpha-blocker and a very weak vasoconstrictor.
*   It produces partial agonistic/antagonistic actions on brain 5-HT receptors and enhances acetylcholine release in the cerebral cortex.

### Therapeutic Uses

| Drug Name | Major Clinical Indications | Route of Administration & Notes |
| :--- | :--- | :--- |
| **Ergotamine** | Migraine headaches (acute attacks) | Available sublingually, orally, or as a suppository (often combined with caffeine). Mostly effective in early stages. Strict daily/weekly dosage limits apply to prevent dependence. |
| **Dihydroergotamine (DHE)** | Severe migraine headaches | Administered intravenously or intranasally. Efficacy is similar to sumatriptan. |
| **Ergometrine** & **Methylergonovine** | Prevention and treatment of [[postpartum hemorrhage]] | Used exclusively in obstetrics as a uterotonic agent to contract the [[uterus]]. |
| **[[Bromocriptine]]** | [[Parkinson's disease]],[[Pharmacology/Jignotes/Anterior Pituitary Hormones/Hyperprolactinemia]]], [[Acromegaly]] | Utilizes its D2 agonist properties. |
| **Dihydroergotoxine** | Dementia (historical/adjunctive) | Claimed to protect altered brain metabolism, though true clinical efficacy is often debated. |

### Adverse Effects and Toxicity (Ergotism)
*   **Gastrointestinal:** Nausea and vomiting are common, primarily mediated by CTZ stimulation. Abdominal pain may also occur.
*   **Vascular/Ischemic:** Because they are significant vasoconstrictors, they can cause muscle cramps, paresthesias, coronary vasospasm, and chest pain.
*   **Chronic Poisoning (Ergotism):** Prolonged exposure leads to severe vasoconstriction accompanied by endothelial damage, [[thrombosis]], vascular stasis, and eventually [[gangrene]].
*   **Fibrotic Complications:** Long-term use of certain derivatives (like methysergide) is associated with retroperitoneal fibrosis, pulmonary fibrosis, and mediastinal fibrosis.
*   **Obstetric:** Known to cause fetal distress and miscarriage in pregnant women due to intense uterine contractions and reduced placental blood flow.
*   **Neurological:** Weakness, and at high doses, CNS stimulation and paresthesias.

### Contraindications

> **Funny Mnemonic for Ergot Contraindications:** 
> Ergot alkaloids strictly constrict your **"PIPES"**
> *   **P**regnancy (Causes miscarriage & fetal distress)
> *   **I**schemic heart disease / Angina (Causes coronary vasospasm)
> *   **P**eripheral vascular disease (Exacerbates ischemia leading to gangrene)
> *   **E**xtreme blood pressure ([[Cardiovascular Diseases|Hypertension]])
> *   **S**epsis / Severe hepatic & renal disease

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
