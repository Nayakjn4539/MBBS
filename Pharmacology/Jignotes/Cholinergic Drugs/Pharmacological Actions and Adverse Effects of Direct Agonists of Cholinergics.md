---
status: pending
tags: []
subject: Pharmacology
topic: Cholinergic Drugs
up: 72
---
# Pharmacological Actions and Adverse Effects of Direct Agonists of Cholinergics

# Direct Cholinergic Agonists
Direct-acting cholinergic agonists (or parasympathomimetics) mimic the actions of the endogenous neurotransmitter [[acetylcholine]] (ACh) by binding directly to and activating cholinoceptors ([[muscarinic receptors]] and [[nicotinic receptors]]). They are broadly classified into choline esters (e.g., acetylcholine, bethanechol, carbachol, methacholine) and naturally occurring alkaloids (e.g., pilocarpine, muscarine, cevimeline).

## Pharmacological Actions
The pharmacological actions of these drugs are primarily mediated through the stimulation of muscarinic receptors (M1–M5) across various organ systems, essentially producing a generalized "rest and digest" physiological response.

### Cardiovascular System
*   **Blood Vessels:** Stimulation of M3 receptors on vascular endothelial cells triggers the release of [[nitric oxide]] (NO), also known as endothelium-derived relaxing factor. This leads to widespread vasodilation and a transient fall in [[blood pressure]]. (Note: If the vascular endothelium is damaged, direct action on the underlying vascular smooth muscle M3 receptors causes vasoconstriction).
*   **Heart:** Activation of M2 receptors in the heart causes a decrease in heart rate (negative chronotropy), decreased conduction velocity across the AV node (negative dromotropy), and a slight decrease in myocardial contractility (negative inotropy). Occasionally, the profound drop in blood pressure can trigger a reflex tachycardia.

### Eye
*   **Iris:** Contraction of the circular muscle of the iris (sphincter pupillae) results in marked miosis (constriction of the pupil).
*   **Ciliary Muscle:** Contraction of the [[Uveal Tract#Ciliary Muscle|ciliary muscle]] leads to accommodation spasm (the eye remains accommodated for near vision).
*   **Intraocular Pressure:** The contraction of the aforementioned muscles puts tension on the trabecular meshwork, opening the canal of Schlemm. This facilitates the outflow of [[aqueous humor]], significantly reducing intraocular pressure. 

### Gastrointestinal Tract
*   Increases the tone, amplitude of contractions, and peristaltic activity of the gastrointestinal smooth muscle.
*   Stimulates the secretory activity of the stomach and intestines, leading to increased gastric acid secretion.
*   Relaxes the gastrointestinal sphincters, facilitating the rapid movement of contents.

### Urinary Tract
*   Contracts the detrusor muscle of the [[urinary bladder]].
*   Relaxes the trigone and bladder sphincter muscles, increasing voiding pressure and promoting urination.

### Respiratory System
*   Contracts bronchial smooth muscle, causing significant bronchoconstriction.
*   Stimulates bronchial glands, leading to an increase in tracheobronchial secretions.

### Exocrine Glands
*   Markedly increases the output of various secretory glands, causing profuse salivation, lacrimation (tearing), and [[Sweating Mechanism|sweating]] (diaphoresis).

### Central Nervous System (CNS)
*   While quaternary amines like acetylcholine and bethanechol do not cross the Blood-Brain Barrier, tertiary amines like pilocarpine can enter the CNS. Central muscarinic stimulation can cause cortical arousal and enhance cognition.

> [!warning] Diagram Alert
> flowchart showing the sequence of events when muscarinic receptors are stimulated in various target organs leading to the classic parasympathetic responses

---

## Adverse Effects
The adverse effects of direct cholinergic agonists are direct extensions of their pharmacological actions, representing a state of parasympathetic overactivity or cholinergic crisis. 

*Mnemonic to remember muscarinic toxicity/adverse effects:* **DUMBBELLSS**
*   **D** - [[Acute Diarrhoeal Diseases|Diarrhea]] and abdominal cramps
*   **U** - Urination (involuntary)
*   **M** - Miosis (pinpoint pupils)
*   **B** - Bronchorrhea (excessive respiratory secretions)
*   **B** - [[Bradycardia]]
*   **E** - Emesis (nausea and vomiting)
*   **L** - Lacrimation
*   **L** - Lethargy
*   **S** - Salivation
*   **S** - Sweating / [[Seizures]]

### Additional Toxicities and Systemic Effects
*   **Cardiovascular:** Severe [[Postural Hypotension|hypotension]], [[cardiac arrhythmias]], and AV block leading to diminished cardiac output and potential [[cardiac arrest]].
*   **Respiratory:** Life-threatening bronchospasm and accumulation of fluids in the respiratory tract.
*   **Ocular:** Blurred vision and difficulty with distance vision due to cycloplegia and accommodation spasm.
*   **Neurological:** High doses of lipid-soluble agents can cause central toxicity, presenting as tremors, confusion, and convulsions.

### Contraindications
Due to their widespread autonomic effects, direct cholinergic agonists must be avoided or used with extreme caution in patients with:
*   [[Bronchial asthma]] or chronic obstructive pulmonary disease (COPD), as they can precipitate severe bronchoconstriction.
*   [[Peptic ulcer disease]], as they stimulate gastric acid secretion.
*   Coronary artery disease or existing hypotension, due to their cardiac depressant and vasodilatory effects.
*   [[Physiology/Jignotes/Thyroid Gland/Hyperthyroidism]], as the sudden drop in blood pressure can trigger an exaggerated reflex tachycardia that may precipitate [[atrial fibrillation]].
*   Mechanical obstruction in the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] or [[Pharmacological Actions and Adverse Effects of Direct Agonists of Cholinergics#Urinary Tract|urinary tract]], as increased smooth muscle tone can lead to perforation.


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
