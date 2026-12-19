---
status: pending
tags: []
subject: Pharmacology
topic: Anticholinergic Drugs
up: 86
---

# Atropine Poisoning

### Atropine Poisoning (Anticholinergic Overdose)

#### **Clinical Features and Effects**
The toxic effects of [[atropine]] and other anticholinergic drugs are direct extensions of their pharmacological blockade of [[muscarinic receptors]]. The clinical presentation can be easily remembered using the classic medical mnemonic:

*   **"Blind as a bat"**: Mydriasis (widely dilated pupils), loss of accommodation (blurred vision), and photophobia.
*   **"Dry as a bone"**: Marked decrease in secretions leading to dry mouth, dry skin, and lack of sweating.
*   **"Red as a beet"**: Flushing and warm skin due to cutaneous vasodilation. 
*   **"Hot as a hare"**: [[Hyperthermia]] (markedly elevated body temperature) secondary to the loss of thermoregulatory sweating. This is especially prominent and dangerous in children.
*   **"Mad as a hatter"**: Central nervous system (CNS) toxicity manifesting as delirium, hallucinations, mental confusion, severe excitement, and restlessness.

**Other Systemic Effects:**
*   **Cardiovascular**: [[Tachycardia]] (rapid pulse) is an early sign. In severe cases, this progresses to a weak and rapid pulse, [[Postural Hypotension|hypotension]], and ultimately cardiovascular collapse.
*   **Respiratory**: Bronchial dilatation occurs initially, but profound respiratory depression can develop in later or severe stages.
*   **Gastrointestinal and Genitourinary**: Decreased smooth muscle tone leads to [[constipation]] and [[urinary retention]].
*   **Severe CNS Depression**: Following the initial excitatory phase, severe poisoning can lead to convulsions, stupor, and fatal [[coma]].

#### **Diagnosis**
*   **Pharmacological Challenge Test**: The administration of Methacholine (5 mg) or Neostigmine (1 mg) subcutaneously will fail to induce the typical muscarinic effects (such as salivation or sweating), thereby confirming the presence of an anticholinergic blockade.

#### **Management and Treatment**
The management of Atropine Poisoning focuses on preventing further absorption, administering the specific pharmacological antidote, and providing rigorous supportive care.

> [!warning] Diagram Alert
> flowchart depicting the step-by-step management of atropine poisoning including diagnosis, decontamination, antidote administration, and symptomatic care

| **Aspect of Management** | **Specific Intervention** | **Rationale / Clinical Notes** |
| :--- | :--- | :--- |
| **Decontamination** | [[Gastric lavage]] with tannic acid | Must be performed immediately if the poison was ingested orally to limit intestinal absorption. *Note: Potassium permanganate (KMnO4) is ineffective at oxidizing atropine and should not be used*. |
| **Specific Antidote** | Physostigmine (0.5–3 mg via slow i.v. or s.c. injection) | As a lipid-soluble anticholinesterase, it rapidly crosses the [[Blood-Brain Barrier\|blood-brain barrier]] to reverse both central (delirium, coma) and peripheral symptoms. Because of its rapid metabolism, the patient may relapse into a coma within 1 to 2 hours, requiring repeated doses. <br><br>*Caution*: It can induce hypotension and [[Common pre-operarive problems and management#Arrhythmias\|arrhythmias]], so it is generally reserved for severe cases. |
| **Alternative Antidote** | Neostigmine | Does not cross the blood-brain barrier, so it cannot antagonize central effects. It is less risky but only useful for reversing peripheral symptoms. |
| **Seizure & Agitation Control** | [[Benzodiazepines]] (e.g., [[Anticonvulsants\|Diazepam]]) | The most suitable agents to safely manage marked excitement, delirium, and convulsions. |
| **Temperature Control** | Cold sponging, ice bags, alcohol sponges | Essential to combat severe hyperthermia and prevent brain damage, particularly in pediatric patients. |
| **Environmental Control** | Dark, quiet room | Minimizes distress from photophobia and reduces external sensory stimulation that could worsen excitement. |
| **Contraindicated Drugs** | Phenothiazines | These agents possess their own inherent antimuscarinic activity and will dangerously intensify the toxicity. |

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
