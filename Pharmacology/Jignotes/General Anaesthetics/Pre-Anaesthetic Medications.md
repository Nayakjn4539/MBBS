---
status: pending
tags: []
subject: Pharmacology
topic: General Anaesthetics
up: 393
---
# Pre-Anaesthetic Medications

### Objectives of Pre-Anaesthetic Medication
Prior to general anaesthesia, specific pharmacological agents are administered to make the anaesthetic experience safer and more pleasant for the patient. The primary objectives of prescribing these agents include:
*   **Decreasing anxiety** and apprehension before the procedure.
*   Providing amnesia for the perioperative events.
*   Providing preoperative and postoperative [[analgesia]].
*   Reducing the required dose of the primary anaesthetic agents.
*   Decreasing gastric acidity and volume to minimize damage in case of pulmonary aspiration.
*   Preventing vagal bradycardia and reducing salivary secretions and respiratory tract secretions.
*   Preventing postoperative nausea and vomiting (PONV).

> [!warning] Diagram Alert
> flowchart showing the goals of pre-anaesthetic medication and the specific drug classes used to target each physiological response

---

### Classes of Pre-Anaesthetic Medications

#### 1. Sedative-Antianxiety Agents (Anxiolytics)
These drugs are primarily used to allay anxiety, facilitate amnesia, and ensure a smooth induction of anaesthesia.
*   **[[Benzodiazepines]]:** The most commonly used agents in this class are [[Anticonvulsants#Diazepam|diazepam]], lorazepam, and [[Barbiturates and Benzodiazepines|midazolam]]. 
    *   They act on the [[limbic system]] to provide a calming effect and a wide margin of safety.
    *   **Midazolam:** Highly preferred because it is fast-acting, water-soluble (less pain on injection), potent, and provides excellent [[anterograde amnesia]] without significant respiratory depression.
    *   **Diazepam & Lorazepam:** Can also be used to supplement anaesthesia, but long-acting agents may prolong recovery.
*   **Antihistamines:** [[Promethazine]] has sedative, antiemetic, and anticholinergic properties, making it a highly effective premedicant, especially in children.

#### 2. Opioid Analgesics
Opioids are administered to relieve preoperative pain, allay fear, smoothen induction, and lower the necessary dose of the primary anaesthetic.
*   **Common Drugs:** [[Morphine]], [[fentanyl]], and [[pethidine]] (meperidine).
*   **Fentanyl:** Often utilized for powerful analgesia along with benzodiazepines for conscious sedation or induction.
*   **Disadvantages:** Opioids can cause respiratory depression, delayed [[gastric emptying]], biliary spasm, and contribute to postoperative [[constipation]], nausea, and vomiting. They may also precipitate bronchospasm in asthmatic patients due to histamine release.

#### 3. Anticholinergics (Antimuscarinics)
These agents are used to prevent [[bradycardia]] caused by vagal stimulation and to dry up respiratory fluids. 
*   **Common Drugs:** [[Atropine]], glycopyrrolate, and [[scopolamine]].
*   **Clinical Advantages:** Drying up secretions prevents laryngospasm and keeps the airway clear. 
*   **Glycopyrrolate vs. Atropine:** Glycopyrrolate is often preferred over atropine because it is highly potent, does not cross the Blood-Brain Barrier (preventing central nervous system side effects), and causes comparatively less [[tachycardia]].

#### 4. Gastric Medications: Proton Pump Inhibitors & Antacids
To mitigate the severe risks associated with [[aspiration pneumonia]], agents are given to increase gastric pH and decrease gastric volume.
*   **[[Proton Pump Inhibitors]]:** Agents like [[omeprazole]] effectively reduce gastric acidity.
*   **H2-receptor antagonists:** [[Ranitidine]] and [[famotidine]] also significantly reduce gastric acid secretion.
*   **Nonparticulate Antacids:** Agents like [[sodium citrate]] are occasionally given to rapidly neutralize existing stomach acid, particularly in obstetric populations.

#### 5. Antiemetics and Prokinetics
Used specifically to reduce gastric volume prior to surgery and prevent postoperative nausea and vomiting (PONV) induced by the anaesthetics or the surgical procedure itself.
*   **Prokinetic agents:** [[Metoclopramide]] is utilized to accelerate gastric emptying and increase the tone of the [[lower esophageal sphincter]], thus preventing aspiration.
*   **Specific Antiemetics:** [[Ondansetron]] (a 5-HT3 antagonist) and [[domperidone]] are routinely used to prevent vomiting.

#### 6. Neuroleptics (Antipsychotics)
Though less common today, select neuroleptic drugs can be used for their tranquilizing and antiemetic properties.
*   **Common Drugs:** [[Chlorpromazine]], [[triflupromazine]], and haloperidol are occasionally administered intramuscularly as premedicants.
*   **[[Droperidol]]:** A butyrophenone occasionally used at the end of surgery specifically for the prevention of PONV.

---

### Summary Table of Pre-Anaesthetic Medications

| Class of Medication | Exemplary Drugs | Primary Pre-Anaesthetic Purpose |
| :--- | :--- | :--- |
| **Benzodiazepines** | Midazolam, Diazepam, Lorazepam | Anxiolysis, anterograde amnesia, sedation |
| **[[Opioid Analgesics]]** | Fentanyl, Morphine, Pethidine | Analgesia, anxiety reduction, decreases GA dose requirement |
| **Anticholinergics** | Glycopyrrolate, Atropine | Prevent vagal bradycardia, reduce salivary/airway secretions |
| **Gastric Acid Reducers** | Omeprazole, Ranitidine, Sodium citrate | Increase gastric pH, prevent damage from aspiration |
| **Antiemetics & Prokinetics** | Ondansetron, Metoclopramide | Prevent postoperative nausea and vomiting, increase gastric emptying |

---

**Mnemonic to remember the goals of Pre-Anaesthetic Medication:**
**"SAAF PAIN"**
*   **S**ecretions reduced (Anticholinergics)
*   **A**cid reduced (PPIs, H2 blockers, Antacids)
*   **A**mnesia provided (Benzodiazepines)
*   **F**ear and anxiety relieved (Benzodiazepines)
*   **P**ost-operative vomiting prevented (Antiemetics)
*   **A**nalgesia provided (Opioids)
*   **I**nhibition of vagal reflexes / prevents bradycardia (Anticholinergics)
*   **N**eutralization of stomach contents (Nonparticulate antacids)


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
