---
status: pending
tags: []
subject: Pharmacology
topic: Environmental Toxicity, Poisoning And Chelating Agents
up: 1371
---

# Rodenticides

*Note: The provided sources do not contain specific pharmacological details, classifications, or targeted antidotes exclusively for rodenticides. The information below reflects the available source material regarding the general classification of pesticides (which include rodenticides), convulsants like strychnine, and the overarching principles of managing environmental toxicity and poisoning.*

### Overview of Pesticides and Rodenticides
*   **Definition**: A pesticide is a chemical or biological compound designed to inhibit the growth of or kill pests. They are categorized based on their target, including agents against insects, fungi, nematodes, weeds, and rodents (rodenticides).
*   **Examples in Sources**: 
    *   [[Strychnine]] is specifically identified as a central nervous system convulsant. 
    *   Other mentioned pesticide classes include organochlorines (e.g., DDT, lindane, aldrin).
*   **Exposure**: Human exposure to these agents can occur as an occupational hazard, through contaminated food, or from the environment. Poisoning can be acute (single large dose or multiple small doses with abrupt onset) or chronic (small doses repeated over a long period with gradual onset).

### Stepwise Care Approach to the Poisoned Patient
The management of any patient exposed to environmental toxicants or poisons involves a highly structured, stepwise approach emphasizing clinical stabilization over immediate identification of the poison.

#### 1. Clinical Stabilization (The ABCs)
Immediate emergency care of the poisoned patient prioritizes the **ABC mnemonic**:
*   **Airway:** Maintain patency.
*   **Breathing:** Maintain adequate oxygenation and ventilation.
*   **Circulation:** Maintain perfusion of vital organs.

#### 2. Clinical Evaluation and Diagnosis
Identification of the substance should not take precedence over basic life support, as the identification process is often slow and unreliable.
*   **Vital Signs and Neurological Status:** Assess respiration, heart rate, blood pressure, pupillary size, body temperature, and level of consciousness.
*   **Toxidromes:** Groupings of signs and symptoms can help identify the class of poison. For example, the mnemonic **DUMBBELS** (Diarrhea, Urination, Miosis, Bronchorrhea/bradycardia, Emesis, Lacrimation, Salivation) is used to identify cholinergic toxicity (e.g., from organophosphate insecticides).
*   **Laboratory and Diagnostic Testing:** Obtain specific tests tailored to the poisoning circumstance. An electrocardiogram (ECG) is useful for detecting QRS interval widening (indicating Na+ channel blockade) or QTc prolongation (indicating K+ channel blockade). Urine toxicology screens may be performed but must be cautiously interpreted due to potential false positives and long detection windows.

#### 3. Decontamination
Efforts to prevent further absorption of the ingested poison include:
*   **Gastric Lavage:** Passing an orogastric tube to withdraw stomach contents, followed by the administration of 10 to 15 mL/kg of saline lavage fluid until the return is clear. *Complications* can include mechanical trauma to the esophagus or stomach, pulmonary aspiration, and vagus nerve stimulation.
*   **Whole Bowel Irrigation (WBI):** Utilized for specific ingestions such as sustained-release pharmaceutical formulations, packets of illicit drugs, or heavy metals like iron.

#### 4. Enhancing Elimination
Various techniques can accelerate the clearance of the toxin from the body:
*   **Multiple-Dose Activated Charcoal (MDAC):** Enhances the elimination of specific drugs (e.g., carbamazepine, dapsone, phenobarbital, quinine, theophylline).
*   **Alkaline Diuresis:** Alkalinization of the urine promotes the excretion of acidic drugs and toxins (e.g., salicylates, barbiturates).
*   **Hemodialysis:** Useful for removing toxins such as methanol, salicylates, and lithium, though it is ineffective for certain highly protein-bound or large volume-of-distribution drugs like digoxin or barbiturates.

#### 5. Antidotal Therapy
When the poison is definitively identified and specific antidotes are available, they should be administered. Common examples include:
*   *Atropine* and *Pralidoxime* for organophosphate poisoning.
*   *Hydroxocobalamin* or *Sodium nitrite/Sodium thiosulfate* for cyanide toxicity.
*   *N-acetylcysteine* for acetaminophen overdose.
*   *Dimercaprol* or *Succimer* as chelating agents for heavy metal poisoning (e.g., arsenic, lead, mercury).

> [!warning] Diagram Alert
> Flowchart illustrating the stepwise management of a poisoned patient: Stabilization (ABCs) -> Clinical Evaluation (Toxidromes/Labs) -> Decontamination -> Enhanced Elimination -> Specific Antidote Therapy

### Prevention Strategies
*   **Proper Storage:** Public education measures must emphasize storing toxic substances in their original containers. Placing insecticides or rodenticides in drink bottles is a major cause of accidental poisoning.
*   **Clear Identification:** Using imprint identifications on solid drugs and proper labeling helps prevent confusion and errors.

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
