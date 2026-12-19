---
status: pending
tags: []
subject: Pharmacology
topic: General Anaesthetics
up: 381
---

# Isoflurane

*   Isoflurane is a widely used, volatile, fluorinated hydrocarbon belonging to the class of inhalation anesthetics.
*   It is primarily utilized for the **maintenance of general anaesthesia** rather than induction, owing to its pungent, ether-like odor that can heavily irritate the respiratory tract.
*   It is considered a safe alternative to older agents like halothane because it undergoes negligible metabolism, significantly reducing the risks of [[Alcohol Toxicity|hepatotoxicity]] and nephrotoxicity.

### **Pharmacokinetics and Physical Properties**
*   **Minimum alveolar concentration (MAC):** 1.15% to 1.28% (indicates high potency; values are additive when combined with [[Nitrous oxide]]).
*   **Blood-gas partition coefficient:** 1.4 to 1.43 (intermediate solubility, allowing for relatively rapid induction and recovery).
*   **Metabolism:** Negligible (only ~0.17% to 0.2% of the absorbed dose is metabolized in the liver), practically eliminating the risk of systemic toxicity related to metabolites (e.g., fluoride ions).
*   **Elimination:** Almost entirely exhaled unchanged through the lungs.

### **Systemic Effects**

#### **1. Cardiovascular System**
*   **Blood Pressure:** Causes a dose-dependent decrease in arterial blood pressure, primarily through a reduction in systemic vascular resistance (profound vasodilation) rather than direct myocardial depression.
*   **[[Cardiac output]]:** Maintained well, unlike halothane which depresses it.
*   **Heart Rate:** Can cause a transient increase in heart rate (reflex tachycardia) due to sympathetic stimulation, especially with rapid increases in the administered concentration.
*   **Arrhythmogenicity:** Does not sensitize the myocardium to circulating [[catecholamines]], making the development of arrhythmias extremely rare.

#### **2. Respiratory System**
*   **Ventilation:** Causes a concentration-dependent respiratory depression, blunting the normal ventilatory responses to hypoxia and hypercapnia. It promotes rapid, shallow breathing.
*   **Airway Dynamics:** Exerts a favorable bronchodilation effect. However, its marked **pungency** can cause airway irritation, leading to coughing, breath-holding, excess secretions, and laryngospasm if used for inhalation induction in awake patients.

#### **3. Central Nervous System (CNS)**
*   **Cerebral Metabolism and Perfusion:** Reduces the cerebral metabolic rate of oxygen (CMRo2) while concurrently acting as a cerebral vasodilator, leading to an increased cerebral blood flow (CBF).
*   **Intracranial pressure (ICP):** The increased CBF can lead to an elevated ICP in patients with poor intracranial compliance. This risk can usually be managed with concurrent hyperventilation (hypocapnia limits the vasodilation).
*   **Seizure Potential:** Unlike enflurane, it does not provoke epileptiform activity on the [[electroencephalogram]] (EEG), making it a very suitable choice for neurosurgical procedures. Pupils do not dilate and light reflex is maintained even at deeper levels of anesthesia.

#### **4. Muscular System**
*   **Skeletal Muscle:** Produces significant relaxation of skeletal muscle on its own and highly potentiates the effects of both depolarizing and nondepolarizing neuromuscular blocking agents.
*   **Uterine Muscle:** Produces profound relaxation of uterine smooth muscle, which restricts its use in obstetrics (e.g., for analgesia during labor or vaginal delivery) due to the severe risk of postpartum hemorrhage.

#### **5. Renal and Hepatic Systems**
*   Reduces renal blood flow and glomerular filtration rate (GFR), leading to a small volume of concentrated urine during surgery.
*   Splanchnic and hepatic blood flows are reduced secondary to decreased systemic blood pressure, but there is no direct hepatotoxicity.

### **Clinical Uses**
*   **Maintenance of General Anaesthesia:** Usually administered at 1% to 2% (~1–2 MAC) via a specialized vaporizer after anesthesia has been induced with an intravenous agent like [[Propofol]] or Thiopentone.
*   **Neurosurgery:** Highly preferred because it reduces cerebral metabolic demand and does not induce seizure activity.
*   **Cardiac Surgery:** Useful because it maintains cardiac output and has a favorable profile regarding myocardial oxygen supply and demand.

### **Adverse Effects and Contraindications**
*   **[[Malignant hyperthermia]]:** Like all volatile halogenated anesthetics, isoflurane can trigger this rare, life-threatening hypermetabolic condition in genetically susceptible individuals (typically treated immediately with Dantrolene).
*   **Airway Irritation:** Pungency restricts its use for inhalation induction, particularly in pediatric populations.
*   **Hypotension:** Should be carefully monitored due to decreased systemic vascular resistance.
*   **Contraindicated in Obstetrics:** Should be avoided in normal labor and delivery due to severe uterine relaxation. 

### **Comparison Table of Pharmacological Properties**

| Property | Value/Characteristic |
| :--- | :--- |
| **Minimum alveolar concentration (MAC)** | ~1.15% - 1.28% |
| **Blood-gas partition coefficient** | 1.43 |
| **Metabolism** | < 0.2% |
| **Cardiovascular effect** | ↓ Blood pressure (via vasodilation), maintained cardiac output |
| **Respiratory effect** | Depressant, bronchodilation, airway irritant (pungent) |
| **CNS effect** | ↓ CMRo2, ↑ cerebral blood flow, ↑ intracranial pressure |
| **Muscle relaxation** | Potent, heavily relaxes uterine smooth muscle |

> [!warning] Diagram Alert
> Flowchart illustrating the systemic effects of isoflurane on the CNS, CVS, and Respiratory systems

### **Mnemonic**
To remember the key characteristics of Isoflurane, use **ISO**:
*   **I**rritating to airways (pungent, causes coughing; thus rarely used for induction).
*   **S**afe for organs (negligible hepatic/renal metabolism or toxicity).
*   **O**utput maintained (Cardiac output is relatively preserved compared to older volatiles like halothane).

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
