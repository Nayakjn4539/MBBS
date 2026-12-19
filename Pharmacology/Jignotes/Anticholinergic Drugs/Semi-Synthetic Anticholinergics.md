---
status: pending
tags: []
subject: Pharmacology
topic: Anticholinergic Drugs
up: 80
---

# Semi-Synthetic Anticholinergics

### **Semi-Synthetic and Synthetic Anticholinergic Drugs**

These are atropine substitutes structurally modified or synthesized to maximize specific desired antimuscarinic effects while minimizing the widespread systemic side effects typically seen with natural alkaloids like [[atropine]].

#### **1. Mydriatics and Cycloplegics (Ophthalmic Use)**
Used primarily as topical eye drops to produce mydriasis (pupillary dilation) and cycloplegia (paralysis of accommodation).
*   **Advantage over Atropine**: They have a much shorter duration of action, which allows for faster recovery of vision and accommodation compared to atropine (which can last for 7–10 days).
*   **Common Drugs**:
    *   **Tropicamide**: Has the shortest duration of action (2–6 hours). Primarily used for testing refractive error and for ocular fundus examination.
    *   **Cyclopentolate**: Intermediate duration of action (up to 24 hours). Frequently used in children for refraction testing and in the treatment of [[Anterior Uveitis|uveitis]] and corneal ulcers to prevent synechiae formation.
    *   **Homatropine**: A semi-synthetic derivative with an action lasting 1–3 days.

#### **2. Antispasmodics and Antisecretory Agents (Gastrointestinal & Genitourinary Use)**
These agents are utilized to relieve smooth muscle spasms in the gastrointestinal, biliary, and genitourinary tracts, and to decrease mucosal secretions.
*   **Common Drugs**:
    *   **Hyoscine butyl bromide**: Used for relaxing gastrointestinal smooth muscles to treat abdominal colic and esophageal spasms. 
    *   **[[Dicyclomine]]**: An antispasmodic commonly used to alleviate spasms in [[irritable bowel syndrome]] and [[dysmenorrhea]].
    *   **Glycopyrrolate**: A quaternary ammonium compound. 
        *   *Key feature*: It is highly ionized and does not cross the Blood-Brain Barrier, thereby lacking central nervous system side effects. 
        *   *Uses*: Used extensively as a pre-anesthetic medication to reduce salivary and pharyngeal secretions, helping to prevent [[aspiration pneumonia]] during surgery. Also used occasionally in the management of [[peptic ulcer disease]].
    *   **[[Propantheline]]** and **Oxyphenonium**: Quaternary compounds used occasionally for their antisecretory and antispasmodic actions.

#### **3. Antiparkinsonian (Central Anticholinergics)**
These are lipid-soluble tertiary amines that readily cross the blood-brain barrier to act on the [[central nervous system]]. They restore the balance between cholinergic and dopaminergic activity in the [[basal ganglia]].
*   **Common Drugs**:
    *   **Trihexyphenidyl** (also known as Benzhexol)
    *   **Benztropine**
    *   **Biperiden**
    *   **Procyclidine**
*   **Indications**:
    *   **Drug-induced parkinsonism**: These are the drugs of choice to treat extrapyramidal symptoms (like acute dystonia and parkinsonism) caused by typical antipsychotic drugs (e.g., haloperidol). *Note: [[Dopamine Precursor - Levodopa|Levodopa]] is ineffective here because antipsychotics block dopamine receptors.*
    *   **[[Parkinson's disease]]**: Used as adjunctive therapy to control resting tremors and rigidity, particularly in early or mild cases of the disease.

#### **4. Inhalational Anticholinergics (Bronchodilators)**
Administered via inhalation to produce local bronchodilation without significant systemic antimuscarinic side effects. Crucially, they do not impair mucociliary clearance or alter the consistency of respiratory secretions.
*   **Short-Acting Muscarinic Antagonists (SAMA)**:
    *   **Ipratropium bromide**: SAMA with a duration of action of 4–6 hours. Used via a metered-dose inhaler or nebulizer.
*   **Long-Acting Muscarinic Antagonists (LAMA)**:
    *   **Tiotropium bromide**: Binds tightly to receptors and provides sustained bronchodilation for 24 hours (allowing once-daily dosing).
    *   **Aclidinium**, **Umeclidinium**, and **Revefenacin**: Newer LAMAs.
*   **Indications**:
    *   **Chronic obstructive pulmonary disease** ([[Chronic Bronchitis|COPD]]): Anticholinergics (especially LAMAs) are the drugs of choice for maintenance therapy.
    *   **[[Bronchial asthma]]**: Used as an add-on therapy or an alternative to beta-2 agonists in acute or refractory asthma attacks.

> [!warning] Diagram Alert
> Classification flowchart of semi-synthetic and synthetic anticholinergics based on clinical utility

#### **Summary of Atropine Substitutes**

| Category | Important Drugs | Primary Clinical Application | Key Pharmacological Feature |
| :--- | :--- | :--- | :--- |
| **Mydriatics** | Tropicamide, Cyclopentolate, Homatropine | Refraction testing, Ocular fundus examination | Shorter duration of action than atropine; applied topically. |
| **Antispasmodics** | Hyoscine butyl bromide, Dicyclomine, Glycopyrrolate | Abdominal colic, Pre-anesthetic medication | Glycopyrrolate does not cross BBB (no central effects). |
| **Antiparkinsonian** | Trihexyphenidyl, Benztropine, Biperiden | Drug-induced parkinsonism, Parkinson's disease | Crosses BBB to exert central anticholinergic action. |
| **Inhalational** | Ipratropium bromide (SAMA), Tiotropium bromide (LAMA) | COPD, Bronchial asthma | Bronchodilation without depressing mucociliary clearance. |

*Mnemonic to remember common synthetic/semisynthetic anticholinergic groups: **MAPI***
* **M**ydriatics (Eye)
* **A**ntispasmodics (GI/GU)
* **P**arkinsonism (CNS)
* **I**nhalational (Lungs)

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
