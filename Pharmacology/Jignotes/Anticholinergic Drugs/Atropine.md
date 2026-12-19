---
status: pending
tags: []
subject: Pharmacology
topic: Anticholinergic Drugs
up: 77
---

# Atropine

### Mechanism of Action
Atropine is a highly selective competitive antagonist at [[muscarinic receptors]]. It acts by binding to cholinoceptors and preventing the effects of [[acetylcholine]] and other cholinergic agonists. Because it antagonizes only muscarinic receptors, the actions of sympathetic innervation are left unopposed. Atropine is highly lipid-soluble and readily crosses the Blood-Brain Barrier to exert central effects.

> [!warning] Diagram Alert
> Flowchart showing the competitive blockade of acetylcholine at muscarinic receptors by atropine, highlighting the lack of effect on nicotinic receptors

### Pharmacological Actions

The pharmacological effects of Atropine manifest across multiple organ systems due to the widespread distribution of muscarinic receptors.

*   **Cardiovascular System (CVS):** Blocks the M2 receptors on the sinoatrial node (SA node), antagonizing vagal tone and causing [[tachycardia]]. 
*   **Eye:** Causes relaxation of the circular muscle of iris and [[Uveal Tract#Ciliary Muscle|ciliary muscle]], leading to passive mydriasis (pupillary dilation) and cycloplegia (paralysis of accommodation). 
*   **Secretions:** Acts as a profound antisecretory agent, significantly reducing salivary secretions, tracheobronchial secretions, and sweat production.
*   **Gastrointestinal (GI) Tract:** Acts as an antispasmodic agent by relaxing the smooth muscle of the GI tract and decreasing intestinal motility.
*   **Respiratory System:** Causes bronchodilation and reduces airway secretions, opposing the bronchoconstrictive effects of parasympathetic activity.
*   **Central Nervous System (CNS):** Due to its ability to cross the blood-brain barrier, high doses can cause CNS stimulation, leading to delirium, hallucinations, and altered mental status.

### Clinical Uses

| Therapeutic Indication | Rationale for Use |
| :--- | :--- |
| **[[Organophosphate Poisoning]]** | Serves as the primary life-saving antidote for toxicity caused by [[insecticides]] and nerve gases. It reverses central and peripheral muscarinic symptoms (e.g., severe airway secretions). The clinical endpoint of adequate atropinization is dried pulmonary secretions and adequate oxygenation. |
| **[[Bradycardia]] / AV Block** | Used to treat [[Abnormal Sinus Rhythms#Sinus Bradycardia\|sinus bradycardia]] and [[atrioventricular block]] by blocking vagal impulses to the heart, thus increasing heart rate and conduction. |
| **Preanesthetic Medication** | Administered prior to surgery to dry up respiratory tract secretions and prevent vagal bradycardia during intubation. |
| **Ophthalmic Examination** | Used topically for refraction testing, particularly in children, due to its potent cycloplegic effects and mydriatic effects. |
| **[[Mushroom Poisoning]]** | Serves as an antidote for rapid-onset mushroom poisoning containing cholinergic substances that block cholinesterases. |

*Note: In organophosphate poisoning, Atropine controls muscarinic symptoms but does NOT treat nicotinic symptoms like muscle fasciculations. An AChE reactivator like pralidoxime must be administered concurrently for muscle paralysis.*

### Adverse Effects & Toxicity

Overdose of Atropine or ingestion of belladonna alkaloids (e.g., Datura plant) results in severe anticholinergic toxicity. Symptoms represent an extension of its pharmacological actions:
*   **CNS:** Delirium, confusion, hallucinations, and agitation.
*   **Systemic:** [[Hyperthermia]] (due to suppressed sweating), tachycardia, warm and dry skin.
*   **Ocular:** Mydriasis (pupillary dilation) and blurred vision.
*   **GI/GU:** [[Constipation]] and [[urinary retention]].

> **Mnemonic for Anticholinergic Toxicity (Atropine Poisoning):**
> *   **Blind as a bat** (Mydriasis / blurred vision)
> *   **Mad as a hatter** (Delirium / hallucinations)
> *   **Red as a beet** (Flushed, warm skin)
> *   **Hot as a hare** (Hyperthermia / no sweating)
> *   **Dry as a bone** (Dry mouth and decreased secretions)

> **Mnemonic for Atropine Indications:**
> Atropine is the antidote for **DUMBBELS** (Cholinergic Crisis):
> **D**iarrhea, **U**rination, **M**iosis, **B**ronchorrhea/**B**radycardia, **E**mesis, **L**acrimation, **S**alivation.

#### Antidote for Atropine Toxicity
Physostigmine, a reversible acetylcholinesterase inhibitor, is the specific antidote for severe [[Atropine poisoning]]. Because it is a tertiary amine, it can cross the blood-brain barrier to reverse both the central and peripheral toxic effects.

### Contraindications
1.  **Closed-Angle Glaucoma:** Atropine causes pupillary dilation, which can crowd the anterior chamber angle, precipitate an acute increase in intraocular pressure, and worsen the condition.
2.  **[[Benign Prostatic Hyperplasia]] (BPH):** It decreases detrusor muscle tone and contracts the bladder sphincter, which can precipitate acute urinary retention in susceptible elderly males.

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
