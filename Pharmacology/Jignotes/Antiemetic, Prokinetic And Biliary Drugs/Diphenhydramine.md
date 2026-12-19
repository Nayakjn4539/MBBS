---
status: pending
tags: []
subject: Pharmacology
topic: Antiemetic, Prokinetic And Biliary Drugs
up: 794
---

# Diphenhydramine

**Classification:** First-generation H1 receptor antagonist (Ethanolamine class).

#### Mechanism of Action
*   **Primary Action:** Acts as a competitive antagonist/inverse agonist at central and peripheral H1 histamine receptors.
*   **Additional Actions:** It possesses significant anticholinergic activity (muscarinic receptor blockade) and readily crosses the Blood-Brain Barrier (BBB), which leads to prominent central nervous system (CNS) effects.

#### Therapeutic Uses
While primarily classed as an antihistamine, its unique pharmacological profileâ€”particularly its central anticholinergic actionâ€”makes it highly useful in several clinical scenarios:

*   **[[Motion Sickness]] and Emesis:** Diphenhydramine exhibits maximum anticholinergic activity and a high ability to cross the BBB. This combination makes it one of the most effective drugs for the prevention and treatment of motion sickness. It is also used as a general antiemetic to control nausea and vomiting mediated by central pathways.
*   **Drug-Induced Extrapyramidal Symptoms (EPS):** It is highly effective in treating acute muscular dystonias, Parkinsonism, and other EPS caused by typical antipsychotic drugs (e.g., haloperidol, phenothiazines) and prokinetic agents (e.g., [[metoclopramide]]). It restores the dopaminergic-cholinergic balance in the [[basal ganglia]] due to its central antimuscarinic properties. For acute dystonic reactions, it is usually administered via intramuscular injection (25-50 mg) or intravenously for rapid relief.
*   **Insomnia:** Due to its strong sedative properties, it is commonly used as an over-the-counter sedative-hypnotic for sleep onset difficulty.
*   **Allergic Reactions and Pruritus:** Used for the symptomatic relief of allergies, urticaria, and itching (available in oral and topical formulations).
*   **Premedication:** Administered prior to the rapid intravenous infusion of drugs like [[vancomycin]] to prevent histamine-mediated Red man syndrome.

#### Pharmacokinetics
*   **Absorption:** Well absorbed following oral administration.
*   **Distribution:** Widely distributed throughout the body, successfully penetrating the CNS.
*   **Metabolism:** Extensively metabolized in the liver via the cytochrome P450 system.
*   **Duration of Action:** Typically lasts for 4 to 6 hours.

#### Adverse Effects
The adverse effect profile is largely an extension of its central and anticholinergic actions:
*   **CNS Effects:** Marked [[sedation]], drowsiness, dizziness, and impairment of psychomotor skills. It can cause paradoxical CNS stimulation (manifesting as restlessness, insomnia, and tremors) at toxic doses, particularly in children.
*   **Anticholinergic Effects:** Dry mouth, blurred vision (mydriasis), [[urinary retention]], and [[constipation]]. It should be used with extreme caution in elderly patients and those with [[benign prostatic hyperplasia]] (BPH) or closed-angle glaucoma.

#### Toxicity and Overdose
Overdose presents with a classic **Anticholinergic toxidrome**:
*   **Symptoms:** Delirium, agitation, tachycardia, flushed and dry skin, dry mucous membranes, dilated pupils, decreased bowel sounds, and urinary retention.
*   **Mnemonic for Anticholinergic Toxicity:** 
    *   *Blind as a bat* (blurred vision/mydriasis)
    *   *Mad as a hatter* (delirium/hallucinations)
    *   *Red as a beet* (flushing)
    *   *Hot as a hare* (hyperthermia)
    *   *Dry as a bone* (dry mouth/skin)
    *   *The bowel and bladder lose their tone* (constipation/urinary retention)
    *   *And the heart runs alone* (tachycardia)

> [!warning] Diagram Alert
> flowchart showing the dual mechanism of action of diphenhydramine blocking both H1 histamine receptors and muscarinic acetylcholine receptors, leading to its varied therapeutic uses and adverse effects

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
