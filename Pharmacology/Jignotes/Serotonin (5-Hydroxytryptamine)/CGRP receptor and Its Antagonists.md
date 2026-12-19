---
status: pending
tags: []
subject: Pharmacology
topic: Serotonin (5-Hydroxytryptamine)
up: 136
---
# CGRP receptor and Its Antagonists

### **Calcitonin Gene-Related Peptide (CGRP)**

#### **Introduction to CGRP**
*   **Structure:** Calcitonin gene-related peptide (CGRP) is a 37-amino acid peptide belonging to the calcitonin family of peptides.
*   **Location & Release:** It acts as a neuropeptide neurotransmitter and is widely distributed in both the central and peripheral nervous systems. It is primarily released from the peripheral and central endings of nociceptive sensory neurons (such as C-fibers).
*   **Physiological Role:** It is a highly potent vasodilator and plays a pivotal role in mediating neurogenic inflammation and pain perception.

#### **Pathophysiological Role in Migraine**
*   **Mechanism:** The exact pathophysiology of a [[migraine]] is complex, but it is heavily linked to the release of vasoactive [[neuropeptides]] from trigeminal nerve endings. CGRP is the most critical among these, acting as a powerful vasodilator of intracranial and cerebral blood vessels.
*   **Correlation with Attacks:** During an acute migraine attack, the plasma concentration of CGRP is significantly elevated.
*   **Response to 5-HT Agonists:** Conventional antimigraine drugs like Sumatriptan (which are 5-HT1B/1D receptor agonists) decrease the release of CGRP, leading to a parallel drop in its plasma concentration and relief of the migraine headache.

---

### **CGRP Antagonists**

With the understanding of CGRP's central role in migraines, novel drugs specifically targeting the CGRP signaling pathway have been developed. These include **small-molecule receptor antagonists (Gepants)** and **Monoclonal Antibodies (mAbs)**. 

> [!warning] Diagram Alert
> Flowchart showing CGRP release from trigeminal nerve endings, its binding to receptors on cranial blood vessels causing neurogenic inflammation and vasodilation, and the specific sites of action of Gepants and Monoclonal antibodies blocking this pathway

#### **1. Small-Molecule CGRP Receptor Antagonists (Gepants)**
These drugs act as competitive antagonists directly at the CGRP receptor. Unlike [[triptans]], they do not possess vasoconstrictive properties, making them a safer alternative for patients with a history of [[ischemic heart disease]] or peripheral vascular disease.

*   **Ubrogepant** 
    *   **Route:** Oral
    *   **Indication:** Acute treatment of migraine attacks.
*   **Rimegepant**
    *   **Route:** Oral
    *   **Indication:** Can be used for *both* the acute treatment and prophylaxis of migraine.
*   **Olcegepant**
    *   **Route:** Intravenous (mainly restricted to clinical/experimental use).

#### **2. Monoclonal Antibodies (mAbs) against the CGRP Pathway**
These are large biological molecules designed for the prophylactic treatment of frequent or chronic migraines. They have a long half-life, allowing for infrequent dosing (e.g., monthly subcutaneous injections). 

These can be divided into two categories based on their specific target:

**A. Antibodies against the CGRP Receptor**
*   **Erenumab**
    *   **Mechanism:** Binds directly to the CGRP receptor, preventing the endogenous CGRP ligand from attaching and activating the receptor.

**B. Antibodies against the CGRP Ligand**
These antibodies bind to the circulating CGRP molecule itself, neutralizing it before it can reach its target receptor.
*   **Eptinezumab** 
*   **Fremanezumab**
*   **Galcanezumab**

> **Mnemonic to remember CGRP Monoclonal Antibodies:**
> **"F-E-G-E"** (Targeting the CGRP pathway is **F**reaking **E**dgy & **G**reat **E**nough!)
> *   **F**remanezumab (Anti-Ligand)
> *   **E**ptinezumab (Anti-Ligand)
> *   **G**alcanezumab (Anti-Ligand)
> *   **E**renumab (Anti-Receptor)

---

### **Summary Table: Drugs Targeting the CGRP Pathway**

| Drug Class | Mechanism of Action | Examples | Clinical Utility in Migraine | Route of Administration |
| :--- | :--- | :--- | :--- | :--- |
| **Gepants** | Small molecule CGRP receptor antagonists | Ubrogepant, Rimegepant, Olcegepant | Acute treatment (Ubrogepant, Rimegepant); Prophylaxis (Rimegepant) | Oral (mostly) |
| **Anti-Receptor mAbs** | Monoclonal antibody blocking the CGRP receptor | Erenumab | Prophylaxis | Subcutaneous |
| **Anti-Ligand mAbs** | Monoclonal antibodies neutralizing the CGRP ligand | Eptinezumab, Fremanezumab, Galcanezumab | Prophylaxis | Subcutaneous |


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
