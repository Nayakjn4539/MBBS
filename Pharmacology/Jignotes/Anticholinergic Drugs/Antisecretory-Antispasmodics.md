---
status: pending
tags: []
subject: Pharmacology
topic: Anticholinergic Drugs
up: 81
---

# Antisecretory-Antispasmodics

### Mechanism of Action
Antisecretory-antispasmodic drugs belong to the broader class of cholinergic antagonists (also known as antimuscarinic agents or parasympatholytics). These agents competitively bind to cholinoceptors (specifically [[muscarinic receptors]] like M1, M2, and M3), thereby preventing the binding and subsequent physiological effects of [[acetylcholine]]. 

By blocking parasympathetic innervation, these drugs inhibit glandular secretions (antisecretory effect) and relax visceral smooth muscle (antispasmodic effect).

> [!warning] Diagram Alert
> Flowchart illustrating the blockade of muscarinic receptors by anticholinergic agents at the neuroeffector junction, leading to decreased intracellular calcium and subsequent smooth muscle relaxation and reduced glandular secretion.

### Antisecretory Agents
The antisecretory properties of antimuscarinic agents are primarily utilized to manage conditions involving excess gastric acid, saliva, and respiratory secretions.

1. **Gastric Acid Suppression:**
   * **[[Pirenzepine]]** and **Telenzepine**: These are selective M1 receptor blockers. 
   * By selectively blocking M1 receptors, they reduce gastric acid secretion (HCl secretion) and are clinically useful in the management of [[peptic ulcer disease]]. 
   * Because of their selectivity, classic anticholinergic side effects (such as [[tachycardia]], dry mouth, and [[urinary retention]]) are rarely seen.
2. **Preanaesthetic Medication:**
   * **Glycopyrrolate**: A quaternary amine that does not cross the Blood-Brain Barrier. It is heavily used in the perioperative setting to decrease oropharyngeal secretions and respiratory secretions, effectively preventing aspiration during general anaesthesia.
   * **[[Atropine]]**: Also used to dry up secretions and prevent vagally mediated [[bradycardia]] during surgical procedures. 

### Antispasmodic Agents
Antispasmodics are used to relieve abnormal spasms or hypermotility of the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] and the genitourinary tract.

#### Gastrointestinal Antispasmodics
* **[[Dicyclomine]]**: The most commonly used agent to relieve [[Chronic abdominal pain|abdominal pain]] and intestinal spasms. It is frequently prescribed for infectious diarrhea and [[dysmenorrhea]].
* **Hyoscine** (**[[Scopolamine]]**): Formulated often as a transdermal patch, this lipid-soluble agent easily crosses the blood-brain barrier. While strongly indicated for [[motion sickness]], it also acts as a potent antispasmodic.
* **[[Propantheline]]**: An older agent used for its antispasmodic properties and historically in peptic ulcer treatment, though it is rarely used today.

#### Genitourinary Antispasmodics (Bladder Relaxants)
These drugs primarily target M3 receptors to cause relaxation of the bladder detrusor muscle while contracting the bladder sphincter. They are the drugs of choice for overactive bladder and urge incontinence.
* **Oxybutynin**
* **Tolterodine**,
* **Fesoterodine**
* **Darifenacin** and **Solifenacin**: Highly selective for the M3 receptor.
* **Trospium**: A quaternary amine that does not cross into the [[central nervous system]], effectively avoiding cognitive side effects like [[Vascular Dementia|dementia]] which can be seen with other agents in this class upon long-term use.

### Summary of Key Antisecretory and Antispasmodic Drugs

| Drug Name | Pharmacological Feature | Primary Clinical Use |
| :--- | :--- | :--- |
| **Pirenzepine** | Selective M1 blocker | Peptic ulcer disease |
| **Glycopyrrolate** | Quaternary amine; no CNS penetration | Preanaesthetic medication, gastroparesis,, |
| **Dicyclomine** | Smooth muscle relaxant | Abdominal pain, infectious diarrhea, dysmenorrhea |
| **Scopolamine** | High lipid solubility | Motion sickness, antispasmodic |
| **Oxybutynin** | M3 receptor blockade | Overactive bladder, urge incontinence |
| **Trospium** | Quaternary amine bladder relaxant | Urge incontinence (avoids CNS side effects), |

### Adverse Effects and Contraindications
Due to the blockade of parasympathetic pathways, patients on antisecretory and antispasmodic drugs frequently experience systemic side effects. 

* **Common Adverse Effects:**
  * Dry mouth (xerostomia)
  * [[Constipation]]
  * Urinary retention
  * Blurred vision and mydriasis (pupillary dilation),
  * Tachycardia
* **Contraindications:**
  * **[[Glaucoma]]**: Specifically angle-closure glaucoma, as mydriasis can precipitate an acute attack.
  * **[[Benign prostatic hyperplasia]] (BPH)**: Can severely worsen urinary retention.
  * **[[Paralytic ileus]]**: Further exacerbates the lack of bowel motility.

*Mnemonic to remember Anticholinergic (Antimuscarinic) Toxicity/Side Effects:*
**"Blind as a bat, Mad as a hatter, Red as a beet, Hot as a hare, Dry as a bone, the Bowel and Bladder lose their tone, and the Heart runs alone."**
* *Blind:* Mydriasis / Blurred vision
* *Mad:* Delirium / CNS effects
* *Red/Hot:* Flushed, warm skin
* *Dry:* Dry mouth / Decreased sweating
* *Bowel/Bladder:* Constipation / Urinary retention
* *Heart:* Tachycardia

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
