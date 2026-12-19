---
status: pending
tags: []
subject: Pharmacology
topic: Antiemetic, Prokinetic And Biliary Drugs
up: 802
---

# Metoclopramide

Metoclopramide is a potent antiemetic agent and prokinetic drug primarily utilized for the management of gastrointestinal dysmotility syndromes and nausea. 

#### Mechanism of Action
*   **Central Action (Antiemetic):** It acts as a potent antagonist at dopamine D2 receptors located in the chemoreceptor trigger zone (CTZ) of the medulla oblongata. By blocking [[Dopamine Precursor - Levodopa|dopamine]] signaling in this region, which lacks a Blood-Brain Barrier, it prevents blood-borne emetogenic signals from reaching the emesis center.
*   **Peripheral Action (Prokinetic):** It enhances gastrointestinal motility by acting on the [[enteric nervous system]]. It significantly increases the tone of the [[lower esophageal sphincter]] (LES) and promotes [[gastric emptying]].

> [!warning] Diagram Alert
> flowchart showing metoclopramide blocking D2 receptors in the CTZ preventing emesis, and simultaneously increasing LES tone and gastric emptying in the GI tract

#### Pharmacokinetics
| Parameter | Characteristics |
| :--- | :--- |
| **Absorption** | Rapidly absorbed after oral ingestion. Peak concentrations are achieved within 1 hour. |
| **Metabolism** | Undergoes sulfation and glucuronide conjugation in the liver. |
| **Excretion** | Principally excreted in the urine. Drug clearance is notably decreased in patients with renal disease and [[Chronic Liver Disease\|liver disease]]. |
| **Half-life (t1/2)** | 4 to 6 hours. The clinical duration of action is typically 1 to 2 hours. |

#### Therapeutic Uses
*   **Gastroparesis:** Considered a first-line therapy for the treatment of diabetic gastroparesis to improve gastric emptying. *Note: Treatment duration must be restricted to less than 12 weeks to minimize the risk of severe neurological adverse effects*.
*   **Chemotherapy-Induced Nausea and Vomiting (Antiemetic):** Used as an adjunctive agent, particularly for delayed emesis (e.g., cisplatin-induced) or when first-line therapies fail.
*   **Medical/Diagnostic Procedures:** Administered as a single intravenous injection (10 mg) to facilitate passage of tubes in upper endoscopy or during contrast radiography of the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]].
*   **Postoperative Nausea and Vomiting (PONV):** Utilized in the management and prevention of post-surgical emesis.
*   *Note:* It is generally **not recommended** for the routine treatment of [[Gastro-oesophageal reflux Disease|gastroesophageal reflux disease]] (GERD) or for use in pediatric patients due to substantial safety concerns and limited overall efficacy.

#### Adverse Effects
Metoclopramide readily crosses the blood-brain barrier, leading to significant central and endocrine side effects.

*   **Extrapyramidal Symptoms (EPS):**
    *   **Acute Dystonia:** Usually occurs acutely after rapid intravenous administration. Presents as abnormal posturing, facial grimacing, muscle spasms, or torticollis.
    *   **Parkinsonian-like Symptoms:** Rigidity and tremors can develop several weeks after initiation of therapy.
    *   **Tardive Dyskinesia:** A severe, sometimes irreversible movement disorder (e.g., lip smacking, tongue protrusion) that can occur with chronic treatment. 
*   **Endocrine Effects:** By blocking dopamine D2 receptors in the [[pituitary gland]], it removes the inhibitory tone on [[prolactin]] secretion. The resulting[[Pharmacology/Jignotes/Anterior Pituitary Hormones/Hyperprolactinemia]]] can cause galactorrhea, [[gynecomastia]], [[amenorrhea]], and impotence.
*   **Other CNS Effects:** Drowsiness, fatigue, and intense restlessness known as akathisia.

#### Management of Metoclopramide Toxicity
If a patient develops acute dystonia or other extrapyramidal symptoms, the drug should be immediately discontinued.
*   Treatment primarily involves the administration of anticholinergic drugs or antihistamines.
*   Specific antidotes include intramuscular injection of [[promethazine]] (25 mg) or [[diphenhydramine]] to rapidly reverse the dystonic reactions.

#### Contraindications
*   Gastrointestinal obstruction, gastrointestinal hemorrhage, or gastrointestinal perforation (due to its strong prokinetic properties).
*   Seizure disorders or concomitant use of drugs causing extrapyramidal symptoms (e.g., antipsychotics).
*  [[General Medicine/Jignotes/Endocrine/Pheochromocytoma]]] (can precipitate a sudden hypertensive crisis).

#### Mnemonic for Metoclopramide Adverse Effects
**M-E-T-O**
*   **M**ovement disorders (Extrapyramidal symptoms like acute dystonia)
*   **E**ndocrine disturbances (elevated prolactin, gynecomastia, galactorrhea),
*   **T**ardive dyskinesia (black box risk with chronic use >12 weeks),
*   **O**bstruction of the gastrointestinal tract is a strict contraindication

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
