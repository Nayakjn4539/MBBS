---
status: pending
tags: []
subject: Pharmacology
topic: General Anaesthetics
up: 380
---

# Halothane

### **Overview of Halothane**
Halothane is a potent, volatile, halogenated hydrocarbon widely recognized as a classical inhalation anaesthetic. It is a clear, colourless, and sweet-smelling liquid at room temperature that must be stored in sealed amber bottles with thymol as a preservative to prevent light-induced decomposition. Although it is non-flammable and non-explosive, its use has declined in developed countries due to toxicity concerns, though it remains in use in developing nations owing to its low cost and favourable induction profile. 

### **Pharmacological Properties**
*   **Potency:** Halothane is a highly potent anaesthetic with a minimal alveolar concentration (MAC) of 0.75%. Due to its high potency, precise control of the inhaled concentration via a specialized vaporizer is essential to avoid severe cardiorespiratory depression.
*   **Analgesia and Muscle Relaxation:** It is a relatively poor analgesic and only a weak skeletal muscle relaxant on its own, often requiring supplementation with [[nitrous oxide]], opioids, and neuromuscular blockers for balanced anaesthesia.

### **Pharmacokinetics (ADME)**
*   **Absorption & Distribution:** Readily absorbed via the lungs. Because it is highly lipid-soluble, it accumulates in adipose tissue during prolonged administration, which can lead to delayed recovery times as the drug slowly leaves fat stores.
*   **Metabolism & Excretion:** While >60% of the drug is exhaled unchanged by the lungs, approximately 20% undergoes hepatic metabolism via the cytochrome P450 system. 
*   **Key Metabolite:** The major metabolic byproduct is trifluoroacetic acid (TFA), which is implicated in significant liver injury.

> [!warning] Diagram Alert
> Flowchart depicting the hepatic metabolism of halothane into trifluoroacetic acid (TFA) and the subsequent mechanism of immune-mediated halothane hepatitis.

### **Systemic Effects by Organ System**

| Organ System | Pharmacological Effect | Clinical Significance |
| :--- | :--- | :--- |
| **Cardiovascular System** | Direct depression of myocardial contractility by interfering with intracellular [[calcium]]. Causes a dose-dependent fall in [[blood pressure]] and bradycardia. | Sensitizes the myocardium to the arrhythmogenic actions of adrenaline, increasing the risk of severe tachyarrhythmias. |
| **Central Nervous System** | Dilates cerebral blood vessels, increasing cerebral blood flow (CBF). | Raises intracranial pressure (ICP), making it dangerous for patients with pre-existing susceptible neurological conditions. |
| **Respiratory System** | Directly suppresses medullary respiratory centers, decreasing alveolar ventilation and increasing arterial CO2. | Acts as a potent bronchodilator, providing maximum bronchodilation in patients with [[bronchial asthma]]. |
| **Uterus** | Relaxes uterine smooth muscle. | Inhibits uterine contractions during parturition, increasing the risk of severe postpartum haemorrhage. Thus, it is avoided in vaginal deliveries. |
| **Skeletal Muscle** | Causes some skeletal muscle relaxation. | Potentiates the actions of competitive neuromuscular blockers, requiring dose adjustments. |

### **Major Adverse Effects**
1.  **Halothane Hepatitis:** A rare (approximately 1 in 10,000 cases) but life-threatening syndrome characterized by fulminant hepatic necrosis. It typically develops several days post-anaesthesia, presenting with fever, anorexia, nausea, rash, and [[Pulmonary Eosinophilia|eosinophilia]]. It is thought to be an immune-mediated response against hepatic proteins that have been trifluoroacetylated by halothane metabolites.
2.  **[[Malignant Hyperthermia]]:** A rare, genetically inherited (autosomal dominant) defect in excitation-contraction coupling. Exposure to halogenated anaesthetics (often combined with succinylcholine) triggers an uncontrolled release of calcium from the sarcoplasmic reticulum. This leads to severe muscle rigidity, accelerated metabolism, metabolic acidosis, tachycardia, and a rapid, lethal spike in body temperature. 
    *   *Treatment:* Immediate withdrawal of the trigger, rapid cooling, oxygenation, and intravenous administration of dantrolene.
3.  **[[Cardiac Arrhythmias]]:** Triggered by the sensitization of the heart to circulating catecholamines. 

### **Clinical Indications & Contraindications**

**Current Clinical Uses:**
*   **Pediatric Anaesthesia:** Its sweet, pleasant, and non-irritating odour makes it highly suitable for the inhalational induction of children.
*   **Developing Nations:** Still extensively used due to its low cost, non-flammable nature, and overall effectiveness.

**Contraindications:**
*   **[[General Medicine/Jignotes/Endocrine/Pheochromocytoma]]:** Strictly contraindicated as it sensitizes the heart to the massive catecholamine surges produced by the tumor, risking fatal arrhythmias.
*   **Obstetrics:** Contraindicated during labour and vaginal delivery due to profound uterine relaxation and bleeding risk.
*   **Raised ICP:** Avoided in patients with head injuries or intracranial tumors.
*   **Previous Hepatic Reaction:** Contraindicated in patients who have previously exhibited unexplained jaundice or liver dysfunction following halothane exposure.

---
### **Memory Aid**
To remember the high-yield facts about Halothane, use the mnemonic **HALOTHANE**:
*   **H** - **H**epatitis risk (Halothane hepatitis)
*   **A** - **A**rrhythmogenic (sensitizes heart to catecholamines)
*   **L** - **L**ow MAC (0.75% = high potency)
*   **O** - **O**bstetrics contraindicated (relaxes uterus, causes bleeding)
*   **T** - **T**hymol used as a preservative (light-sensitive)
*   **H** - **H**yperthermia trigger (Malignant hyperthermia)
*   **A** - **A**sthma friendly (excellent bronchodilator)
*   **N** - **N**on-irritant (sweet odour, great for pediatric induction)
*   **E** - **E**levates ICP (increases cerebral blood flow)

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
