---
status: pending
tags: []
subject: Pharmacology
topic: Antiemetic, Prokinetic And Biliary Drugs
up: 789
---

# Anti-Emetic Prokinetic Drugs

### Overview of Prokinetic and Antiemetic Agents

[[Prokinetic drugs]] are medications that enhance coordinated gastrointestinal motility and transit of material in the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] without stimulating large, uncoordinated contractions. They primarily achieve this by facilitating the release of [[Acetylcholine]] from the [[enteric nervous system]]. 

Many prokinetic agents also exhibit strong antiemetic properties by antagonizing specific receptors in the Chemoreceptor Trigger Zone (CTZ) located in the area postrema of the medulla oblongata. The lack of a Blood-Brain Barrier at the CTZ allows these drugs to effectively neutralize emetogenic stimuli in the blood and [[cerebrospinal fluid]].

---

### Major Antiemetic Prokinetic Drugs

#### 1. Metoclopramide
[[Metoclopramide]] is the prototype benzamide derivative that functions as both a robust antiemetic agent and a prokinetic agent.

**Mechanism of Action:**
Metoclopramide exerts its effects via three distinct receptor interactions:
*   **D2 receptor antagonism:** Blocks D2 receptors in the Chemoreceptor Trigger Zone to produce a central antiemetic effect. It also blocks D2 receptors in the gut, which normally inhibit gastrointestinal motility.
*   **[[5-HT receptors and signaling mechanisms#5-HT4 Receptor|5-HT4 receptor]] agonism:** Stimulates 5-HT4 receptors on myenteric neurons, promoting the release of Acetylcholine, which enhances [[gastric emptying]] and increases [[Lower Esophageal Sphincter]] (LES) tone.
*   **[[5-HT receptors and signaling mechanisms#5-HT3 Receptor|5-HT3 receptor]] antagonism:** At higher doses, it blocks 5-HT3 receptors in the CTZ and solitary tract nucleus, providing additional antiemetic efficacy, particularly against chemotherapy-induced nausea and vomiting.

> [!warning] Diagram Alert
> Flowchart showing the multi-receptor mechanism of Metoclopramide on D2, 5-HT4, and 5-HT3 receptors leading to prokinetic and antiemetic effects

**Pharmacokinetics:**
*   Rapidly absorbed orally, but undergoes variable first-pass metabolism.
*   Readily crosses the Blood-Brain Barrier and placental barrier.
*   Excreted primarily by the kidneys (dose adjustment required in [[Acute renal failure|renal failure]]).

**Clinical Uses:**
*   **[[Gastro-oesophageal reflux Disease|Gastroesophageal Reflux Disease]] (GERD):** Increases LES tone and accelerates gastric emptying, preventing acid reflux.
*   **Gastroparesis:** Drug of choice for diabetic gastroparesis and post-operative delayed gastric emptying.
*   **Emesis:** Highly effective against postoperative nausea and vomiting (PONV) and radiation/chemotherapy-induced emesis.

**Adverse Effects:**
Because it crosses the Blood-Brain Barrier, it causes significant central side effects:
*   **Extrapyramidal Symptoms (EPS):** Includes acute dystonia, akathisia, and Parkinsonism (more common in children and young adults).
*   **Tardive dyskinesia:** A potentially irreversible movement disorder with chronic use.
*   *[[Pharmacology/Jignotes/Anterior Pituitary Hormones/Hyperprolactinemia]]]:** Due to D2 blockade in the [[pituitary gland]], leading to galactorrhea, [[gynecomastia]], and menstrual irregularities.

> **Mnemonic for Metoclopramide Side Effects: "METO"**
> **M** - Movement disorders (Extrapyramidal Symptoms / Tardive dyskinesia)
> **E** - Endocrine issues (Hyperprolactinemia, galactorrhea)
> **T** - Tiredness ([[Sedation]] / drowsiness)
> **O** - Out of bowels ([[Acute Diarrhoeal Diseases|Diarrhea]])

#### 2. Domperidone
[[Domperidone]] is a D2 receptor antagonist structurally related to butyrophenones, sharing the prokinetic and antiemetic actions of Metoclopramide.

**Mechanism of Action & Pharmacokinetics:**
*   Acts exclusively as a D2 receptor antagonist.
*   **Crucial Difference:** It crosses the Blood-Brain Barrier poorly. Therefore, its action is restricted to peripheral sites and the Chemoreceptor Trigger Zone (which lies outside the BBB).

**Clinical Uses:**
*   Treatment of nausea and vomiting of various etiologies.
*   Preferred over Metoclopramide for preventing emesis in patients taking [[Dopamine Precursor - Levodopa|Levodopa]] or [[Bromocriptine]] for [[Parkinson's disease]], as it does not counteract the central therapeutic effects of these antiparkinsonian drugs.

**Adverse Effects:**
*   Extremely low incidence of Extrapyramidal Symptoms and sedation.
*   Can still cause Hyperprolactinemia because the pituitary gland is also located outside the BBB.

---

### Comparison Table: Metoclopramide vs. Domperidone

| Feature | Metoclopramide | Domperidone |
| :--- | :--- | :--- |
| **Mechanism** | D2 antagonist, 5-HT4 agonist, 5-HT3 antagonist | D2 antagonist only |
| **Blood-Brain Barrier** | Crosses easily | Poor penetration |
| **Extrapyramidal Symptoms** | High risk | Very low risk |
| **Use in Parkinson's** | Contraindicated | Preferred antiemetic |
| **Efficacy in GERD** | High | Moderate |

---

### Other Relevant Prokinetic Drugs

#### 3. Cisapride
*   **Mechanism:** A pure 5-HT4 receptor agonist that releases Acetylcholine in the myenteric plexus. It lacks D2 antagonist activity, so it possesses NO antiemetic properties and causes NO Extrapyramidal Symptoms.
*   **Toxicity:** Withdrawn from many markets due to serious fatal [[cardiac arrhythmias]] (Torsades de pointes) and QT prolongation. 

#### 4. Erythromycin
*   **Mechanism:** A macrolide antibiotic that acts as a potent agonist at motilin receptors in the upper gastrointestinal tract.
*   **Use:** Often used intravenously for acute exacerbations of diabetic gastroparesis or to clear the stomach of blood prior to endoscopy. 

---

### Biliary Drugs

Medications affecting the biliary system are primarily utilized to dissolve gallstones or manage chronic cholestatic liver diseases.

#### 1. Ursodeoxycholic Acid (Ursodiol)
Ursodeoxycholic acid is a naturally occurring hydrophilic bile acid.

**Mechanism of Action:**
*   Decreases the cholesterol content of [[bile]] by reducing hepatic cholesterol secretion and intestinal cholesterol absorption.
*   Stabilizes hepatocyte membranes and provides cytoprotection against cytotoxic hydrophobic bile acids.

**Clinical Uses:**
*   **[[Primary Biliary Cholangitis]] (PBC):** Drug of choice. It delays disease progression, reduces serum hepatobiliary enzymes, and improves transplant-free survival.
*   **Gallstone dissolution:** Used for the medical dissolution of small, non-calcified cholesterol gallstones in patients unfit for surgery.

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
