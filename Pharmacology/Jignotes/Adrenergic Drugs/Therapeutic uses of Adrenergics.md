---
status: pending
tags: []
subject: Pharmacology
topic: Adrenergic Drugs
up: 99
---
# Therapeutic uses of Adrenergics

### Therapeutic Uses of Adrenergic Drugs (Sympathomimetics)

Adrenergic drugs, also known as sympathomimetics, mimic the actions of endogenous [[catecholamines]] ([[epinephrine]], [[norepinephrine]], and [[Dopamine Precursor - Levodopa|dopamine]]). Because of their wide range of actions on various [[adrenergic receptors]] ($\alpha$ and $\beta$), they have diverse clinical applications across multiple organ systems. 

#### 1. Vascular Uses
*   **Hypotensive States and [[Shock]]**:
    *   In emergent situations, intravenously infused pressor agents are used to elevate [[blood pressure]] and maintain [[cerebral circulation]] and coronary perfusion.
    *   **[[Cardiogenic Shock]]**: **Dopamine** and **Dobutamine** (a selective $\beta_1$-agonist) are preferred as they exert a positive inotropic effect to increase [[cardiac output]] without prominent intense vasoconstriction at low to moderate doses.
    *   **Spinal Anaesthesia-induced Hypotension**: **Ephedrine** or **[[Vasopressor Agents#Phenylephrine|Phenylephrine]]** is the drug of choice to increase peripheral vascular resistance and restore blood pressure.
*   **[[Therapeutic uses of Adrenergics|Anaphylactic Shock]]**: 
    *   **Epinephrine** (**Adrenaline**) is the absolute drug of choice. It reverses cardiovascular collapse (via $\alpha_1$ and $\beta_1$ receptors) and relieves bronchospasm (via $\beta_2$ receptors). It is typically administered via intramuscular injection (1:1000 dilution).
*   **Local Vasoconstriction**:
    *   **Prolongation of Local Anaesthesia**: **Epinephrine** (in dilutions of 1:100,000 to 1:200,000) is frequently combined with local anaesthetics (like [[lidocaine]]). The resulting vasoconstriction delays systemic absorption, prolongs the anaesthetic effect, and minimizes systemic toxicity.
    *   **Control of local bleeding**: Topical application of epinephrine or phenylephrine is used to control [[Vitamin K|epistaxis]] (nosebleeds) or capillary oozing from superficial wounds.
*   **Nasal Decongestion**:
    *   $\alpha_1$-agonists such as **Xylometazoline**, **Oxymetazoline**, **Phenylephrine**, and **Pseudoephedrine** constrict mucosal blood vessels. They are widely used as nasal drops, sprays, or oral formulations for symptomatic relief in [[allergic rhinitis]] and upper respiratory infections.

#### 2. Cardiac Uses
*   **[[Cardiac Arrest]]**: Intravenous or intracardiac **Epinephrine** is used to stimulate the myocardium and restore electrical activity during cardiac arrest.
*   **[[Atrioventricular Block]] (AV Block)**: **Isoprenaline** (a non-selective $\beta$-agonist) is sometimes utilized to temporarily maintain heart rate in [[Stokes-Adams syndrome]] or complete heart block pending pacemaker insertion.
*   **Acute Congestive Heart Failure**: Short-term intravenous infusion of **Dobutamine** or **Dopamine** provides inotropic support in acute decompensated [[heart failure]].

#### 3. Respiratory Uses
*   **[[Bronchial Asthma]] and Chronic Obstructive Pulmonary Disease (COPD)**:
    *   Selective **Beta-2 Adrenergic Agonists** are the mainstay of bronchodilator therapy due to their ability to relax bronchial smooth muscle.
    *   *Relievers (Short-acting)*: **Salbutamol** (Albuterol) and **Terbutaline** are used as rescue inhalers for acute bronchospasm.
    *   *Controllers (Long-acting)*: **Salmeterol** and **Formoterol** are used for long-term maintenance therapy.

#### 4. Ophthalmic Uses
*   **Mydriasis**: **Phenylephrine** is used topically to dilate the pupil for fundus examination. Unlike anticholinergics, it produces mydriasis without causing cycloplegia (loss of accommodation).
*   **[[Glaucoma]]**:
    *   $\alpha_2$-agonists such as **Apraclonidine** and **Brimonidine** reduce intraocular pressure by decreasing [[aqueous humor]] production and increasing uveoscleral outflow, making them useful in open-angle glaucoma.

#### 5. Central Nervous System (CNS) Uses
*   **[[Attention Deficit Hyperactivity Disorder]] (ADHD)**: CNS stimulants like **Amphetamine**, **Methylphenidate**, and **Lisdexamfetamine** improve attention, focus, and task execution.
*   **[[Narcolepsy]]**: **Amphetamine**, **Dextroamphetamine**, and **Modafinil** are utilized to promote wakefulness and prevent sleep attacks.
*   **[[Obesity]]**: Certain amphetamine derivatives (e.g., **Phentermine**) act on the [[hypothalamic feeding center]] to suppress appetite. However, their use is heavily restricted due to the high risk of tolerance and dependence.

#### 6. Genitourinary and Uterine Uses
*   **Overactive Bladder**: **[[Mirabegron]]**, a selective $\beta_3$-agonist, relaxes the detrusor muscle during the storage phase, thereby increasing bladder capacity and treating urge incontinence.
*   **Premature Labour**: Selective $\beta_2$-agonists (known as [[tocolytics]]), such as **Ritodrine**, **Salbutamol**, and **Isoxsuprine**, are used to relax the pregnant uterus and delay preterm birth.

#### 7. Other Specialized Uses
*   **Drug Withdrawal Syndromes**: **Clonidine** (a centrally acting $\alpha_2$-agonist) is used to blunt the sympathetic overactivity associated with opioid withdrawal, alcohol withdrawal, and nicotine withdrawal.
*   **Tourette's Syndrome**: **Clonidine** and **Guanfacine** are FDA-approved as adjuncts to manage tics and behavioral symptoms.

---
**Mnemonic for Therapeutic Uses of Adrenaline:**
To remember the specific clinical applications of Epinephrine (Adrenaline), use the mnemonic **ABCDE**:
*   **A** - **Anaphylactic shock** (Drug of choice)
*   **B** - **Bronchial asthma** (Acute severe exacerbations, though $\beta_2$-agonists are preferred)
*   **C** - **Cardiac arrest**
*   **D** - **Duration** of local anaesthesia prolongation
*   **E** - **Epistaxis** control (local vasoconstrictor)

> [!warning] Diagram Alert
> Flowchart summarizing the target receptors (alpha-1, alpha-2, beta-1, beta-2, beta-3) and their corresponding primary therapeutic applications.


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
