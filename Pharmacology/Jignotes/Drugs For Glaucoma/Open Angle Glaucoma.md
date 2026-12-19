---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Glaucoma
up: 109
---

# Open Angle Glaucoma

### Open Angle Glaucoma Pharmacotherapy

Open-angle glaucoma is the most common form of [[glaucoma]] in the United States. It is characterized by progressive glaucomatous optic nerve damage despite sometimes having intraocular pressure (IOP) in the normal range, though elevated IOP is a major risk factor. 

Current medical therapy aims to lower the intraocular pressure to delay or prevent disease progression. This is achieved through two primary strategies:
1. Decreasing aqueous humor production at the [[ciliary body]].
2. Increasing aqueous outflow through the trabecular meshwork or the uveoscleral pathways.

There is no single consensus on the best IOP-lowering algorithm, but a stepwise medical approach is typically utilized based on the patient's health, age, and ocular status.

> [!warning] Diagram Alert
> Flowchart illustrating the mechanisms of aqueous humor production in the ciliary body and the dual outflow pathways (trabecular vs. uveoscleral), highlighting the specific target sites of action for each class of anti-glaucoma drugs

---

#### 1. Prostaglandin Analogues (First-Line Therapy)
Prostaglandin analogues have largely replaced beta-adrenergic blockers as the first-line medical therapy for open-angle glaucoma. Latanoprost is widely considered the drug of choice for this condition. 
*   **Examples:** Latanoprost, Travoprost, Bimatoprost, and Tafluprost. 
*   **Mechanism of Action:** They act as prodrugs that bind to FP receptors (linked to the Gq-PLC-IP3-Ca2+ pathway) to increase uveoscleral outflow. Latanoprostene bunod is a newer analogue containing a [[nitric oxide]]-donating moiety that additionally enhances traditional outflow through the trabecular meshwork.
*   **Clinical Advantages:** These agents are highly favored due to their potent IOP-lowering effect, convenient once-daily dosing, and low incidence of systemic side effects.
*   **Adverse Effects:** They can cause local side effects such as [[cystoid macular edema]] in aphakic patients. 

#### 2. Beta-Adrenergic Blockers
Historically the first-line choice, these are now frequently used as adjuncts or alternatives to prostaglandins.
*   **Examples:** Timolol, Carteolol, and Levobunolol (non-selective); Betaxolol (beta-1 selective).
*   **Mechanism of Action:** They decrease aqueous humor production at the ciliary epithelium.
*   **Adverse Effects:** Systemic absorption can exacerbate respiratory conditions like [[bronchial asthma]] and chronic obstructive pulmonary disease ([[Chronic Bronchitis|COPD]]), particularly with non-selective agents like Timolol. Cardiovascular side effects include [[bradycardia]]. They can also cause depression and impotence. The beta-1 selective agent Betaxolol has a reduced incidence of respiratory complications. Non-selective beta blockers are strictly contraindicated in patients with [[asthma]] or severe heart failure.

#### 3. Alpha-2 Adrenergic Agonists
*   **Examples:** Apraclonidine, Brimonidine.
*   **Mechanism of Action:** They act dually by decreasing aqueous humor production and increasing uveoscleral outflow.
*   **Adverse Effects:** Apraclonidine is associated with lid retraction. Brimonidine can cross the Blood-Brain Barrier and cause CNS depression, making it extremely unsafe and contraindicated in infants.

#### 4. [[Carbonic Anhydrase Inhibitors]] (CAIs)
*   **Examples:** Topical drops include Dorzolamide and Brinzolamide. Oral agents include [[Acetazolamide]] and Methazolamide.
*   **Mechanism of Action:** They decrease aqueous humor production by inhibiting the enzyme carbonic anhydrase within the ciliary body.
*   **Clinical Usage:** Open-angle glaucoma is a major indication for these drugs, and they are often combined with other diuretics/agents when patients are resistant to monotherapy.

#### 5. Cholinergic Agonists (Miotics)
*   **Examples:** [[Cholinergic Drugs|Pilocarpine]], Carbachol.
*   **Mechanism of Action:** These agents stimulate muscarinic receptors causing miosis (pupillary constriction). This leads to the contraction of the [[Uveal Tract#Ciliary Muscle|ciliary muscle]] and the sphincter pupillae muscle, which exerts traction on the scleral spur, thereby opening the angle and increasing trabecular outflow.
*   **Clinical Usage:** Typically considered a second-line therapy for open-angle glaucoma. 
*   **Adverse Effects:** Can cause brow ache (referred pain from ciliary spasm), accommodation spasm, and increased risk of [[retinal detachment]] due to tractional pull.

#### 6. Rho Kinase Inhibitors
*   **Examples:** Netarsudil.
*   **Mechanism of Action:** This newer class of drugs increases aqueous outflow specifically by inducing relaxation of the trabecular meshwork.

#### 7. Sympathomimetics
*   **Examples:** [[Epinephrine]], Dipivefrine.
*   **Mechanism of Action:** They increase uveoscleral outflow. Their use has largely been superseded by newer, safer alternatives.

---

### Summary of Anti-Glaucoma Medications

| Drug Class | Examples | Primary Mechanism of Action | Notable Side Effects / Contraindications |
| :--- | :--- | :--- | :--- |
| **Prostaglandin Analogues** | Latanoprost, Bimatoprost | Increases uveoscleral outflow | Cystoid macular edema |
| **Beta Blockers** | Timolol, Betaxolol | Decreases aqueous humor production | Bronchospasm (contraindicated in asthma), bradycardia |
| **Alpha-2 Agonists** | Brimonidine, Apraclonidine | Decreases production & increases uveoscleral outflow | CNS depression (unsafe in infants), lid retraction |
| **Carbonic Anhydrase Inhibitors** | Dorzolamide, Acetazolamide | Decreases aqueous humor production | Systemic acidosis (with oral forms) |
| **Cholinergic Agonists** | Pilocarpine | Increases trabecular outflow via miosis | Brow ache, accommodation spasm, retinal detachment |
| **Rho Kinase Inhibitors** | Netarsudil | Increases trabecular outflow | Local site reactions |

### Easy-to-Remember Mnemonic
To remember the primary mechanism of action for the main drug classes, use the mnemonic **"ABCD versus P"**:
*   **A**lpha-2 agonists, **B**eta-blockers, and **C**arbonic anhydrase inhibitors **D**ecrease production.
*   **P**rostaglandins and **P**ilocarpine promote **P**assage (Increase outflow).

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
