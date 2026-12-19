---
status: pending
tags: []
subject: Pharmacology
topic: Antiemetic, Prokinetic And Biliary Drugs
up: 788
---

# Emetics

#### Definition and Overview
Emetics are pharmacological agents used to deliberately induce emesis (vomiting). They were traditionally employed in clinical toxicology to expel ingested toxic substances from the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] before substantial systemic absorption could occur.

#### Physiology of Emesis
Vomiting is a complex protective reflex coordinated by the central nervous system to rid the stomach and intestines of ingested toxic substances. It is driven by several key neuroanatomical sites:
*   **Vomiting Center (VC):** Located in the lateral reticular formation of the medulla oblongata. It coordinates the somatic and autonomic motor mechanisms of vomiting (e.g., diaphragm contraction, abdominal muscle contraction, and relaxation of the upper esophageal sphincter).
*   **Chemoreceptor Trigger Zone (CTZ):** Located in the area postrema at the floor of the fourth ventricle. It lacks a functional Blood-Brain Barrier, allowing it to constantly monitor blood and [[cerebrospinal fluid]] for circulating toxins, drugs, and endogenous mediators.
*   **Nucleus Tractus Solitarius (NTS):** Receives afferent signals from the vagus nerve and splanchnic afferents of the gut, detecting ingested irritants.
*   **Other Inputs:** Cerebral cortex (anticipatory nausea, smells, sights, psychiatric triggers) and [[vestibular apparatus]] (motion sickness).
*   **Receptors Involved:** The pathways utilize multiple neurotransmitter receptors, predominantly 5-HT3 receptors, D2 receptors, M1 muscarinic receptors, H1 histamine receptors, NK1 receptors, and CB1 receptors.

> [!warning] Diagram Alert
> Flowchart showing the afferent pathways (CTZ, vestibular apparatus, GI tract, cerebral cortex) converging on the Vomiting Center in the medulla oblongata and the efferent pathways leading to the vomiting reflex

#### Classification of Emetics
Emetics are classified based on their primary site of action (central, peripheral, or mixed). 

| Drug Name | Mechanism of Action | Clinical Features & Usage |
| :--- | :--- | :--- |
| **Apomorphine** | Acts centrally. It is a powerful dopamine agonist that directly stimulates the **D2 receptors** in the Chemoreceptor Trigger Zone (CTZ). | Administered parenterally (usually IM or SC). Historically used to induce rapid vomiting, but it can cause severe respiratory depression and CNS depression. Its use as an emetic is largely obsolete in modern medicine. |
| **Ipecacuanha (Syrup of Ipecac)** | Acts both centrally and peripherally. Contains the active plant alkaloids **[[emetine]]** and **cephaeline**. It causes direct local irritation of the gastric mucosa (peripheral) and directly stimulates the CTZ (central). | Given orally. Historically a staple in home first aid kits for poisoning. Its use is now strongly discouraged due to variable efficacy, delayed onset, and interference with the administration of activated charcoal. |

#### Current Clinical Status of Emetics
The routine use of emetics for gastric decontamination in cases of acute drug overdose or [[poisoning]] is currently **obsolete and no longer recommended** by medical toxicology consensus guidelines. 

*Reasons for obsolescence:*
1.  **Delay in Definitive Treatment:** They delay the administration or reduce the effectiveness of more reliable treatments like activated charcoal and oral [[antidotes]].
2.  **Risk of Complications:** Emesis induction increases the risk of severe complications such as pulmonary aspiration, gastric rupture, and esophageal tears (Mallory-Weiss syndrome).
3.  **Lack of Efficacy:** Clinical studies show a lack of evidence proving that chemically induced emesis reliably improves patient morbidity or mortality outcomes.

#### Absolute Contraindications for Inducing Emesis
Even during the era when emetics were widely used, specific conditions strictly prohibited their administration to prevent fatal complications. 

**Mnemonic:** Do not make the patient **P.U.K.E.**
*   **P** - **Petroleum distillates** / Hydrocarbons (High risk of aspiration leading to severe chemical pneumonitis or lipoid pneumonia).
*   **U** - **Unconscious patients** or those with altered mental status (Loss of protective gag reflex leads to catastrophic pulmonary aspiration).
*   **K** - **Korrosives** (Corrosives) like strong acids and alkalis (Vomiting re-exposes the esophagus and pharynx to the caustic agent, risking severe coagulation necrosis, liquefaction necrosis, and esophageal perforation).
*   **E** - **Epileptic patients** or those exposed to convulsant poisons, e.g., strychnine (Risk of triggering [[seizures]] or aspirating vomit during an active seizure).

#### Modern Alternatives to Emetics in Gastric Decontamination
Because emetics have been abandoned, alternative methods for gastric decontamination are utilized in highly specific clinical scenarios:
1.  **[[Gastric Lavage]] (Stomach Wash):** Passing an orogastric tube to wash out the stomach contents with saline. (Rarely used today; reserved only for massive, life-threatening ingestions presenting within 1 hour).
2.  **Activated Charcoal (including MDAC - Multiple Dose Activated Charcoal):** Given orally or via nasogastric tube to adsorb the toxin in the gut lumen, preventing its systemic absorption.
3.  **Whole Bowel Irrigation (WBI):** Using a polyethylene glycol (PEG) solution to rapidly flush out the entire GI tract. Specifically used for "body packers" (illicit drug packets), heavy metals like iron toxicity, and sustained-release pharmaceutical formulations.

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
