---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Glaucoma
up: 113
---

# Miotics for Open Angle Glaucoma

### Mechanism of Action of Miotics in Open Angle Glaucoma

Miotics (parasympathomimetic agents) lower intraocular pressure (IOP) by enhancing the drainage of [[aqueous humor]] through the conventional outflow pathway. 

*   **Receptor Activation:** These drugs stimulate [[muscarinic receptors]] (primarily M3) in the eye. 
*   **Muscle Contraction:** This causes the contraction of the sphincter pupillae muscle (resulting in miosis or pupillary constriction) and the [[Uveal Tract#Ciliary Muscle|ciliary muscle]]. 
*   **Outflow Facilitation:** Contraction of the ciliary muscle exerts a tractional pull on the scleral spur. This mechanical tension stretches and widens the spaces within the trabecular meshwork and Schlemm's canal, significantly increasing trabecular outflow of the aqueous humor and subsequently reducing the intraocular pressure.

> [!warning] Diagram Alert
> Flowchart demonstrating the pathway from muscarinic receptor activation to the widening of the trabecular meshwork and reduction in IOP

### Classification of Miotic Agents

Miotics used in [[Open Angle Glaucoma]] are classified based on their mechanism of cholinergic activation into direct-acting and indirect-acting agents.

| Drug Class | Specific Drugs | Clinical Notes |
| :--- | :--- | :--- |
| **Direct-Acting Cholinergic Agonists** | [[Cholinergic Drugs\|Pilocarpine]] | The most commonly used miotic. Acts directly on muscarinic receptors. Currently relegated to **second-line therapy** for Open Angle Glaucoma due to frequent dosing requirements and ocular side effects. |
| | Carbachol | Administered topically. Causes minimal systemic muscarinic effects with proper application, but has a longer duration than pilocarpine. |
| **Indirect-Acting Cholinomimetics (Irreversible AChE Inhibitors)** | Echothiophate | An organophosphate that irreversibly inhibits acetylcholinesterase. It has a prolonged duration of action but carries a higher risk of systemic toxicity and severe ocular side effects. |

### Clinical Status in Open Angle Glaucoma

While highly efficacious at lowering intraocular pressure, miotics are now rarely used as first-line agents for Open Angle Glaucoma. This is primarily due to the availability of better-tolerated, once-daily medications (like prostaglandin analogues and beta-blockers) and the significant visual disturbances caused by the constant contraction of the ciliary muscle and pupil. They are typically reserved as **second-line or third-line adjunctive therapies**. 

### Adverse Effects

The adverse effects of miotics are primarily related to their localized cholinergic action on the eye structures, though systemic absorption can occasionally occur.

*   **Spasm of accommodation:** Constant contraction of the ciliary muscle fixes the lens for near vision, resulting in induced [[myopia]] (blurring of distance vision).
*   **Brow ache:** A severe, dull, aching pain around the eyes and forehead caused by continuous ciliary muscle spasm.
*   **Diminished Night Vision:** Marked miosis prevents adequate light from entering the eye, making it difficult for patients to see in dim or dark environments.
*   **[[Retinal Detachment]]:** The tractional pull exerted by the contracting ciliary muscle on the peripheral retina can predispose individuals (especially highly myopic patients) to retinal tears and detachment.
*   **[[Cataract]] Formation:** Long-term use of strong irreversible indirect-acting agents like echothiophate is strongly associated with the development of lens opacities.
*   **Iris cysts:** Another complication specifically linked to chronic use of echothiophate.
*   **Systemic Cholinergic Toxicity (Rare):** If absorbed systemically, they can cause nausea, vomiting, [[Epidemiology & control of acute diarrheal disease|diarrhea]], [[bradycardia]], salivation, and bronchospasm. 

**Mnemonic to remember side effects of Miotics:**
**M.I.O.T.I.C.S.**
*   **M**yopia (Spasm of accommodation)
*   **I**ris cysts (Especially with Echothiophate)
*   **O**pacity of the lens (Cataracts)
*   **T**ractional Retinal Detachment
*   **I**nflammation (Can worsen anterior uveitis)
*   **C**iliary spasm (Results in Brow Ache)
*   **S**ystemic parasympathetic effects (Sweating, Salivation, Bronchospasm)

### Contraindications

*   **Inflammatory conditions of the eye:** Miotics are strictly contraindicated in [[anterior uveitis]] and iridocyclitis because the constricted, inflamed pupil is highly prone to adhering to the anterior lens capsule, forming permanent posterior synechiae.
*   **History of Retinal Detachment:** Avoided due to the increased tractional pull on the retina. 
*   **[[Bronchial Asthma]] and [[Chronic Bronchitis|COPD]]:** Must be used with extreme caution or avoided, as systemic absorption can precipitate severe bronchospasm.
*   **Conditions requiring intact night vision:** Patients who drive at night may face significant hazards due to extreme miosis.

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
