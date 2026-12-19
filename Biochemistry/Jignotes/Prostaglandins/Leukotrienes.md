---
status: pending
tags: []
subject: Biochemistry
topic: Prostaglandins
up: 458
---
# Leukotrienes

### **Overview of Leukotrienes**
Leukotrienes are a highly potent class of [[eicosanoids]] derived from the 20-carbon polyunsaturated fatty acid, [[arachidonic acid]]. They are synthesized primarily in [[Functions of Blood\|leukocytes]] (such as [[Leukocyte Classification#Neutrophils|neutrophils]], [[Neutrophil Structure and Function|eosinophils]], mast cells, and [[macrophages]]) as well as in the [[spleen]], [[lung]], and [[heart]]. Unlike prostaglandins and [[thromboxanes]], leukotrienes do not possess a cyclic ring structure (such as a cyclopentane or oxane ring). Instead, their chemical structure is characterized by a linear carbon chain containing a conjugated triene system (three conjugated double bonds). The subscript number in their name (e.g., 4 in LTB4) denotes the total number of double bonds present in the molecule.

> [!warning] Diagram Alert
> flowchart showing the synthesis of leukotrienes from arachidonic acid via the lipoxygenase pathway

### **Biosynthesis of Leukotrienes**
The synthesis of leukotrienes occurs via the [[lipoxygenase pathway]], distinguishing it from the [[cyclooxygenase pathway]] used for prostaglandins and thromboxanes. 

1. **Release of Precursor:** Synthesis is initiated when phospholipase A2 releases arachidonic acid from cell membrane [[phospholipids]] (primarily [[phosphatidylinositol]]) in response to cellular signals like increased intracellular [[calcium]].
2. **Oxygenation:** The enzyme 5-lipoxygenase (5-LOX) acts on arachidonic acid to form an unstable intermediate called 5-hydroperoxyeicosatetraenoic acid (5-HPETE).
3. **Formation of LTA4:** 5-HPETE is rapidly converted into [[Leukotrienes|Leukotriene A4]] (LTA4), which serves as the primary precursor for all other leukotrienes.
4. **Divergent Pathways:**
   * LTA4 can be converted into Leukotriene B4 (LTB4).
   * Alternatively, the addition of [[glutathione]] to LTA4 forms Leukotriene C4 (LTC4).
   * Sequential cleavage of amino acids (glutamate and glycine) from LTC4 yields Leukotriene D4 (LTD4) and Leukotriene E4 (LTE4).

---

### **Classification and Functions**
Leukotrienes act as powerful local hormones (paracrine hormones) and primarily mediate the [[Termination of Acute Inflammatory Response|inflammatory response]], allergic reactions, and [[hypersensitivity]]. They persist in the body for up to 4 hours before being inactivated by omega-oxidation and beta-oxidation in [[mitochondria]] and [[peroxisomes]].

#### **1. LTB4 (The Chemotactic Leukotriene)**
* **Source:** Produced predominantly in neutrophils.
* **Functions:** 
  * Acts as an extremely potent chemotactic agent that attracts neutrophils and eosinophils to the site of [[inflammation]].
  * Promotes the adhesion of [[Functions of Blood|white blood cells]] to the vascular endothelium.
  * Triggers the release of [[Lysosomes#Lysosomal Enzymes|lysosomal enzymes]] and generation of [[reactive oxygen species]] from leukocytes.

#### **2. Cysteinyl Leukotrienes (LTC4, LTD4, LTE4)**
* **Structure:** These are peptide-linked leukotrienes containing amino acids (e.g., [[cysteine]]).
* **Clinical Designation:** Together, they constitute the slow-reacting substance of anaphylaxis (SRS-A).
* **Functions:**
  * **Respiratory:** Induce intense contraction of airway smooth muscle, leading to severe bronchoconstriction. 
  * **Vascular:** Cause vasoconstriction and markedly increase capillary permeability, resulting in [[edema]].
  * **Pathology:** They are the primary mediators of [[asthma]] and severe anaphylactic shock. SRS-A is 100 to 1000 times more potent than [[histamine]] in stimulating allergic reactions.

| Leukotriene Type | Key Producing Cells | Primary Functions in the Body | Pathological Role |
| :--- | :--- | :--- | :--- |
| **LTB4** | Neutrophils | Chemotaxis, leukocyte adhesion, release of lysosomal enzymes | Promotes acute inflammation |
| **LTC4, LTD4, LTE4** | Mast cells, [[basophils]], macrophages | Bronchoconstriction, increased capillary permeability, vasoconstriction | Mediators of asthma and [[anaphylaxis]] (SRS-A) |

> **Funny Mnemonic to Remember Leukotriene Functions:**
> * **LTB4:** **L**eukocytes **T**ravel **B**riskly (Mediates chemotaxis and WBC adhesion).
> * **LTC4, D4, E4:** **L**ungs **T**ighten & **C**onstrict, **D**ifficulty **E**xhaling (Mediates bronchoconstriction and anaphylaxis).

---

### **Clinical Pharmacology and Applied Biochemistry**

The lipoxygenase pathway is a major target for pharmacological intervention, especially in the treatment of asthma and allergic disorders.

#### **1. Aspirin-Exacerbated Respiratory Disease (AERD)**
* **Mechanism:** Nonsteroidal anti-inflammatory drugs (NSAIDs) like [[aspirin]] irreversibly inhibit the cyclooxygenase enzyme (COX-1 and COX-2) but have **no effect** on the lipoxygenase (LOX) pathway. 
* **Clinical Consequence:** Prolonged use of aspirin blocks the synthesis of prostaglandins, shunting all available arachidonic acid into the uninhibited lipoxygenase pathway. This causes an overproduction of leukotrienes (especially LTC4, LTD4, LTE4), leading to severe bronchospasm and a condition known as aspirin-induced asthma or aspirin-exacerbated respiratory disease.

#### **2. Pharmacological Inhibitors of Leukotrienes**
* **Corticosteroids (e.g., [[cortisol]], prednisone):** Act upstream by inhibiting phospholipase A2, completely blocking the release of arachidonic acid from the membrane. This prevents the synthesis of BOTH prostaglandins and leukotrienes, making them highly effective anti-inflammatory and antiasthmatic agents.
* **[[5-Lipoxygenase Inhibitors]] (e.g., Zileuton):** Specifically block the 5-lipoxygenase enzyme, preventing the conversion of arachidonic acid into 5-HPETE and subsequent leukotrienes. Used in the management of asthma and [[ulcerative colitis]].
* **[[Leukotriene Receptor Antagonists]] (e.g., Montelukast, Zafirlukast):** Compete with cysteinyl leukotrienes at their receptor sites on bronchial smooth muscle, preventing bronchoconstriction and airway inflammation in asthmatic patients.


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
