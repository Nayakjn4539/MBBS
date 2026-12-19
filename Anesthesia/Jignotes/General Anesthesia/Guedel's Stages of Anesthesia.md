---
status: pending
tags: []
subject: Anesthesia
topic: General Anesthesia
up: 93
---

# Guedel's Stages of Anesthesia

# Guedel's Stages of General Anesthesia

Arthur E. Guedel originally described the signs and stages of general anesthesia based on the clinical observations of patients undergoing slow inhalational induction with diethyl ether. While modern, ultra-fast-acting induction agents (like propofol) drive patients through these stages so rapidly that they are rarely clinically distinct today, understanding them remains a fundamental cornerstone of anesthesia education and is highly tested in examinations.

### Easy-to-Remember Mnemonic for the Four Stages
To remember the chronological progression of Guedel's stages, use this simple mnemonic: 
**A**nesthesiologists **E**njoy **S**urgical **M**astery
* **A**nalgesia (Stage 1)
* **E**xcitement / Delirium (Stage 2)
* **S**urgical Anesthesia (Stage 3)
* **M**edullary Paralysis (Stage 4)

---

### Comprehensive Breakdown of Guedel's Stages

| Stage & Name | Characteristics & Clinical Presentation | Respiration | Pupils & Eye Movement | Reflexes Abolished |
| --- | --- | --- | --- | --- |
| **Stage 1: Analgesia** | Spans from the beginning of induction to the loss of consciousness. <br><br>• The patient remains conscious but experiences a progressive loss of pain sensation. <br>• The stage officially ends when the patient loses consciousness. | Irregular | • Small and constricted <br>• Eyes are divergent (normal resting position) | None (All reflexes remain intact) |
| **Stage 2: Excitement** | Spans from the loss of consciousness to the onset of rhythmic respiration. <br><br>• Also known as the stage of paradoxical excitement. <br>• This is the most dangerous stage for airway reactivity. The patient is highly prone to laryngospasm, vomiting, and erratic movements. | Irregular | • Large and dilated (This is specifically driven by **sympathetic stimulation** during the excitement phase) <br>• Eyes are divergent and roving | Eyelash reflex |
| **Stage 3: Surgical Anesthesia** | Spans from the onset of regular breathing to respiratory paresis. <br><br>• This is the target stage where surgical procedures are safely performed. <br>• It is subdivided into four distinct planes based on muscle tone and reflex loss (see detailed table below). | Regular & Rhythmic | • Pupils progressively dilate across planes <br>• Eyes become fixed centrally | Progressively abolished (Conjunctival &rarr; Corneal &rarr; Laryngeal &rarr; Carinal) |
| **Stage 4: Medullary Paralysis** | The overdose stage. <br><br>• Severe central nervous system depression affecting the medullary centers. <br>• Leads to complete respiratory cessation and cardiovascular collapse. | Apnea (Respiration stops completely) | • Fully dilated <br>• Fixed centrally | All reflexes abolished |

---

### Detailed Sub-Classification of Stage 3 (Surgical Anesthesia)

Stage 3 is a dynamic continuum where the depth of anesthesia is carefully titrated. It is divided into four planes.

| Plane | Key Milestones & Explanations | Pupil Size & Eye Position | Reflexes Abolished |
| --- | --- | --- | --- |
| **Plane 1** | From the onset of rhythmic respiration to the cessation of eye movement. | Constricted; Eyes are divergent (roving initially, then fixed) | Conjunctival, Pharyngeal, Skin |
| **Plane 2** | From the cessation of eye movement to the beginning of respiratory paresis. | Medium (half-dilated); Eyes fixed centrally | Corneal |
| **Plane 3** | From respiratory paresis to complete intercostal muscle paralysis. <br><br>• **Clinical Pearl:** This is the target plane for intubation because the laryngeal reflexes are completely abolished here. | Small to 3/4 dilated; Eyes fixed centrally | Laryngeal |
| **Plane 4** | Diaphragmatic paralysis begins. <br><br>• Dangerously deep anesthesia. Respiration becomes distinctly jerky as the diaphragm fails. | Fully dilated; Eyes fixed centrally | Carinal, Anal sphincter |

---

### High-Yield Exam Pearls & Explanations

* **The Hallmark of Stage III:** The most reliable clinical indicator that a patient has successfully bypassed the dangerous excitement phase and entered Stage III (Surgical Anesthesia) is the **onset of regular, rhythmic respiration**.
* **The Sequence of Reflex Loss:** Reflexes are lost in a very specific, predictable order as anesthesia deepens. The **eyelash reflex is the first to disappear**, marking the exact moment of loss of consciousness. The **carinal reflex is the very last to go**. 
* **How to test the Carinal Reflex:** The carinal reflex is tested by passing a suction catheter down the endotracheal tube to touch the tracheal carina; a positive reflex will initiate a cough.
* **The Paradox of Reflex Return During Emergence:** When a patient is waking up, reflexes return in the exact opposite sequence of their disappearance. Therefore, the carinal reflex returns first, and the eyelash reflex returns last. 
  * *Why does swallowing appear before coughing if the carinal reflex returns first?* Theoretically, the cough reflex comes back first. However, generating an effective cough requires forceful, coordinated effort from the diaphragm and respiratory muscles, which remain partially depressed. Swallowing requires less coordinated muscular force, making it clinically apparent earlier during emergence.
* **Pupillary Dilation Mechanics:** Do not confuse the pupillary dilation in Stage 2 with the dilation in Stage 4. 
  * Stage 2 dilation is driven by **sympathetic nervous system stimulation** (the body's "fight or flight" response during the excitement phase). 
  * Stage 4 dilation is a late, ominous sign caused by profound medullary depression and severe hypoxia.
* **Modern Clinical Relevance:** Because of the rapid onset of contemporary intravenous induction agents (e.g., propofol), patients transit from awake (Stage 1) to surgical anesthesia (Stage 3) in mere seconds, effectively masking Stage 2. However, these classical stages can still be distinctly observed during a slow inhalational induction, which is frequently used in pediatric anesthesia.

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
