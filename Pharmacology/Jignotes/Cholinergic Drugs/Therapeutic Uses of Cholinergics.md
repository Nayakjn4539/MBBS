---
status: pending
tags: []
subject: Pharmacology
topic: Cholinergic Drugs
up: 74
---

# Therapeutic Uses of Cholinergics

> [!warning] Diagram Alert
> Flowchart categorizing cholinergic drugs into direct-acting agonists and indirect-acting acetylcholinesterase inhibitors with their corresponding target organs

*Mnemonic for Therapeutic Uses:* **MAGIC BED**
*   **M**yasthenia Gravis
*   **A**lzheimer's Disease
*   **G**laucoma
*   **I**leus (Paralytic) & Intestinal atony
*   **C**hallenge test for Asthma
*   **B**ladder atony (urinary retention)
*   **E**ye surgeries (Miosis)
*   **D**ry mouth (Sjögren's syndrome)

### 1. Ophthalmic Uses (Eye Disorders)
Cholinergic drugs stimulate the [[muscarinic receptors]] in the eye, causing contraction of the sphincter pupillae muscle (producing miosis) and the [[Uveal Tract#Ciliary Muscle|ciliary muscle]] (facilitating [[aqueous humor]] outflow).
*   **[[Glaucoma]]**: [[Cholinergic Drugs|Pilocarpine]] and Carbachol are used topically to lower intraocular pressure in open-angle glaucoma and acute angle-closure glaucoma. Echothiophate, an irreversible acetylcholinesterase inhibitor, is rarely used as a miotic agent due to systemic side effects and potential to cause iris cysts and cataracts.
*   **Induction of Miosis**: Used during ophthalmic surgery to counteract mydriasis.

### 2. Gastrointestinal and Urinary Tract Disorders
These drugs increase the tone and motility of smooth muscles in the gastrointestinal and urinary tracts via M3 receptors.
*   **Postoperative Urinary Retention & Bladder Atony**: Bethanechol (a direct-acting choline ester) and Neostigmine are used to stimulate the detrusor muscle and relax the bladder sphincter.
*   **[[Paralytic Ileus]] & Gastroparesis**: Bethanechol and Neostigmine are beneficial in increasing gastrointestinal motility, especially postoperatively when there is no mechanical obstruction.

### 3. Neuromuscular Junction (NMJ) Disorders
Acetylcholinesterase inhibitors (Indirect-acting cholinergics) increase the availability of [[acetylcholine]] at the neuromuscular junction.
*   **[[Myasthenia Gravis]]**:
    *   *Treatment*: Pyridostigmine is the drug of choice for long-term maintenance. Neostigmine is also utilized in managing the disease.
    *   *Diagnosis (Tensilon Test)*: Edrophonium, an ultra-short-acting agent, is injected intravenously to diagnose Myasthenia gravis and differentiate a myasthenic crisis (muscle weakness improves with the drug) from a cholinergic crisis (muscle weakness worsens with the drug).
*   **Reversal of Neuromuscular Blockade**: Neostigmine or Edrophonium are administered to reverse the effects of nondepolarizing neuromuscular blockers (e.g., Vecuronium, Pancuronium) post-surgery. *Note: [[Atropine]] or Glycopyrrolate must be given prior to or simultaneously with these agents to prevent severe muscarinic side effects like [[bradycardia]] and excessive salivation.*

### 4. Central Nervous System (CNS) Disorders
Deficiency of cholinergic neuronal function in the brain is a hallmark of [[Alzheimer's disease]].
*   **Alzheimer's Disease**: Centrally acting, lipid-soluble reversible anticholinesterases like Donepezil, Rivastigmine, and Galantamine are used to enhance cognitive functions by increasing cerebral acetylcholine levels. Tacrine was the first drug in this class but is now obsolete due to severe [[Alcohol Toxicity|hepatotoxicity]] and adverse ADR profile.

### 5. Secretory Disorders (Autoimmune/Radiation)
Stimulation of M3 receptors on exocrine glands enhances salivary, lacrimal, and sweat secretions.
*   **Sjögren's Syndrome & [[Xerostomia]]**: Pilocarpine and Cevimeline are administered orally to stimulate [[salivary glands]] and lacrimal glands, relieving dry mouth and dry eyes (especially following radiation therapy for head and neck cancers).

### 6. Toxicology / Antidotes
*   **Anticholinergic Poisoning**: Physostigmine, a tertiary amine that readily crosses the Blood-Brain Barrier, is the specific antidote for poisoning by central and peripheral anticholinergic drugs (e.g., Atropine, Belladonna, Datura).

### 7. Diagnostic Uses
*   **Bronchial Challenge Test**: Methacholine is administered via inhalation to diagnose subclinical [[bronchial asthma]] or bronchial airway hyperreactivity.

### Summary Table: Therapeutic Indications of Cholinergic Agents

| Drug Class | Drug | Primary Therapeutic Indication(s) |
| :--- | :--- | :--- |
| **Direct Agonists** | Bethanechol | [[Urinary retention]], Paralytic ileus |
| | Carbachol | Glaucoma (topical administration) |
| | Pilocarpine | Glaucoma, Xerostomia (Sjögren's syndrome) |
| | Cevimeline | Xerostomia (Sjögren's syndrome) |
| | Methacholine | Diagnosis of Bronchial hyperreactivity |
| **Indirect Agonists (Reversible)** | Neostigmine | Myasthenia gravis, Reversal of neuromuscular blockade, Paralytic ileus |
| | Pyridostigmine | Myasthenia gravis (Drug of choice) |
| | Edrophonium | Diagnosis of Myasthenia gravis (Tensilon test) |
| | Physostigmine | Antidote for Anticholinergic poisoning |
| | Donepezil, Rivastigmine | Alzheimer's disease |
| **Indirect Agonists (Irreversible)**| Echothiophate | Glaucoma (rarely used therapeutically) |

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
