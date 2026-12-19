---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Peptic Ulcer
up: 786
---

# Drugs for GERD

### Drugs for Gastroesophageal Reflux Disease (GERD)

[[Gastro-oesophageal reflux Disease|Gastroesophageal Reflux Disease]] (GERD) is a functional or anatomical disorder characterized by the reflux of acidic gastric contents into the esophagus. This condition is typically caused by a loss of tone in the [[lower esophageal sphincter]] (LES) or due to anatomical defects such as a hiatus hernia. Chronic exposure of the esophageal mucosa to acid leads to heartburn, [[esophagitis]], mucosal erosions, and potentially pre-malignant conditions like [[Barrett's esophagus]]. 

The primary goals of pharmacotherapy in GERD are:
1. Complete resolution of [[Chronic Suppurative Otitis Media Atticoantral#Symptoms|symptoms]].
2. Healing of esophageal lesions (erosive esophagitis).
3. Prevention of disease complications (e.g., esophageal strictures, [[adenocarcinoma]]).

> [!warning] Diagram Alert
> flowchart showing the pathogenesis of GERD focusing on decreased lower esophageal sphincter tone and increased intra-abdominal pressure, linked to the anatomical sites of action for PPIs, H2 blockers, and prokinetics

#### Classification of Drugs Used in GERD

| Drug Class | Mechanism of Action in GERD | Examples |
| :--- | :--- | :--- |
| **[[Proton Pump Inhibitors]] (PPIs)** | Profoundly suppress gastric acid secretion by blocking the proton pump. | [[Omeprazole]], [[Pantoprazole]], [[Lansoprazole]], [[Esomeprazole]], [[Rabeprazole]], [[Dexlansoprazole]] |
| **[[H2 Receptor Antagonists]]** | Reduce gastric acid secretion by competitively blocking H2 receptors. | [[Ranitidine]], [[Cimetidine]], [[Famotidine]], Nizatidine |
| **Prokinetic Agents** | Increase lower esophageal sphincter tone and accelerate [[gastric emptying]]. | [[Metoclopramide]], [[Domperidone]], [[Mosapride]] |
| **Antacids** | Chemically neutralize existing gastric acid. | [[Calcium carbonate]], [[Magnesium hydroxide]], Aluminum hydroxide |
| **Alginates** | Form a physical barrier (raft) floating on gastric contents to prevent reflux. | Sodium alginate |
| **Potassium-Competitive Acid Blockers (PCABs)** | Reversibly block the K+ binding site of the proton pump. | Vonoprazan, Revaprazan |

---

#### Detailed Pharmacology of GERD Medications

**1. Proton Pump Inhibitors (PPIs)**
*   **Mechanism of Action:** These are prodrugs activated in the acidic environment of the parietal cell canaliculi. They covalently bind to the sulfhydryl groups of the H+/K+-ATPase enzyme (proton pump), causing irreversible inactivation. 
*   **Clinical Role:** PPIs are the **drugs of choice** for all stages of GERD, especially moderate-to-severe disease and erosive esophagitis. They consistently maintain an intragastric pH > 4 for about 18 hours a day, which is optimal for mucosal healing. 
*   **Administration:** Should be taken 30 minutes before a meal (usually breakfast), as food stimulates acid secretion, which is required to activate the drug. 
*   **Adverse Effects:** Generally safe, but long-term use is associated with [[vitamin B12 deficiency]], osteoporosis-related fractures (hip, wrist, spine), and increased risk of enteric infections like Clostridium difficile infection or [[aspiration pneumonia]]. 

**2. H2 Receptor Antagonists (H2 Blockers)**
*   **Mechanism of Action:** Competitively inhibit histamine at the H2 receptors of the [[parietal cells]], thereby decreasing basal and stimulated gastric acid secretion. They do not affect lower esophageal sphincter tone.
*   **Clinical Role:** Used primarily for mild or stage 1 GERD, or as "on-demand" therapy for infrequent heartburn. They are less effective than PPIs for healing esophagitis. 
*   **Adverse Effects:** Generally well-tolerated. Cimetidine is notorious for causing antiandrogenic effects (like [[gynecomastia]] and impotence) and for inhibiting cytochrome P450 enzymes, leading to numerous drug interactions. 

**3. Prokinetic Agents**
*   **Mechanism of Action:** Enhance gastrointestinal motility by increasing the resting tone of the lower esophageal sphincter and accelerating gastric emptying. They primarily act via D2 receptor antagonism and/or 5-HT4 receptor agonism. They have no direct effect on gastric acid secretion.
*   **Clinical Role:** Utilized as adjuncts in patients whose GERD is complicated by gastroparesis or delayed emptying. They are not recommended as monotherapy for refractory GERD.
*   **Adverse Effects:** Metoclopramide crosses the Blood-Brain Barrier and can cause extrapyramidal symptoms (e.g., acute dystonia, parkinsonism). 

**4. Antacids and Alginates**
*   **Antacids:** Weak bases that rapidly neutralize gastric acid to provide quick but short-lived relief (2-3 hours) of mild heartburn. They are ineffective at healing esophagitis.
*   **Alginates:** Often formulated with antacids. They increase the viscosity of gastric contents and form a thick, frothy "raft" that physically impedes the reflux of acid into the esophagus.

**5. Potassium-Competitive Acid Blockers (PCABs)**
*   **Mechanism of Action:** These agents block basal and food-induced acid secretion by reversibly competing with potassium at the H+/K+-ATPase enzyme. 
*   **Clinical Role:** Newer alternatives approved in some regions for the healing and prevention of erosive esophagitis and non-erosive reflux disease.

---

#### Special Clinical Scenarios

*   **GERD in Pregnancy:** Highly prevalent due to increased intra-abdominal pressure and progesterone-mediated relaxation of the lower esophageal sphincter. 
    *   *First-line:* Antacids, Sodium alginate, or [[Sucralfate]].
    *   *Second-line:* H2 receptor antagonists (with Cimetidine having the most established safety record; Nizatidine should be avoided).
    *   *Refractory/Complicated cases:* Proton Pump Inhibitors (like Lansoprazole or Pantoprazole) are reserved when benefits outweigh risks.
*   **Extraintestinal Manifestations of GERD:** Acid reflux can present atypically as noncardiac chest pain, [[asthma]], laryngitis, or [[chronic cough]]. These manifestations usually require empirical treatment with high-dose Proton Pump Inhibitors.

---

**Mnemonic to remember GERD Drug Classes:**
**"PHAP"** (Think of the sound of an acid burp/reflux)
*   **P** - Proton Pump Inhibitors
*   **H** - H2 Receptor Antagonists
*   **A** - Antacids & Alginates
*   **P** - Prokinetic Agents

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
