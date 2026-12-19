---
status: pending
tags: []
subject: Pharmacology
topic: Alcohols
up: 553
---

# Alcohol Toxicity

### Ethanol Toxicity

#### Acute Intoxication
Acute ingestion of large quantities of [[Alcohol - Acute and Chronic|ethanol]] acts as a primary [[central nervous system]] depressant. Clinical manifestations include unawareness, stupor, [[Postural Hypotension\|hypotension]], [[Hypoglycemia in neonate\|hypoglycemia]], respiratory depression, coma, and potentially death. Due to severe respiratory depression, the margin between anesthetic and lethal concentrations is dangerously narrow.

**Management of Acute Toxicity:**
*   **Airway and Breathing:** Maintain a patent airway and prevent aspiration of vomitus, utilizing tracheal intubation and positive pressure respiration if necessary.
*   **Decontamination:** [[Gastric lavage]] is helpful only if the patient presents very soon after ingestion.
*   **Supportive Care:** Provide intravenous fluids to maintain electrolyte and hydration balance. 
*   **Metabolic Correction:** Correct hypoglycemia promptly with an intravenous [[glucose]] infusion. Administer [[Vitamin B1|thiamine]] (100 mg IV in a glucose solution) to prevent the precipitation of Wernicke's encephalopathy.
*   **Elimination:** Hemodialysis may be employed in severe, life-threatening cases to hasten the elimination of alcohol.

#### Chronic Toxicity (Alcohol Use Disorder)
Chronic consumption of alcohol leads to profound, multisystemic organ damage.
*   **Hepatic Damage:** The toxic metabolite acetaldehyde promotes oxidative stress, lipid peroxidation, and glutathione depletion. This cascade leads to [[fatty liver]] (steatosis), cellular necrosis, and eventually irreversible alcoholic cirrhosis.
*   **Neurological Deficits:** Nutritional deficiencies, specifically of Vitamin B1, lead to severe neurological conditions such as Wernicke's encephalopathy and Korsakoff's psychosis.
*   **Teratogenicity:** Ethanol readily crosses the placental barrier, causing fetal alcohol syndrome, which manifests as low IQ, [[Congenital Toxoplasmosis|microcephaly]], profound growth retardation, and characteristic facial anomalies.
*   **Oncological Risk:** Chronic use drastically increases the incidence of oropharyngeal, esophageal, and hepatic malignancies.
*   **Other Systems:** Immune function is heavily depressed, and skeletal myopathy may occur.

#### Alcohol Withdrawal Syndrome
Physical dependence results in a characteristic withdrawal syndrome hours to days after alcohol cessation.
*   **Early Symptoms:** Anxiety, sweating, [[tachycardia]], tremor, insomnia, hallucinations, and [[seizures]].
*   **[[Barbiturates and Benzodiazepines|Delirium Tremens]]:** A severe medical emergency occurring 2 or more days after withdrawal, characterized by profound delirium, hallucinations, tachycardia, and potentially fatal fever or cardiac arrhythmias.
*   **Management:** Long-acting [[benzodiazepines]] like [[Anticonvulsants#Diazepam|diazepam]] or chlordiazepoxide are the standard drugs of choice to suppress withdrawal symptoms. In patients refractory to benzodiazepines, alternative agents such as phenobarbital, [[dexmedetomidine]], or [[propofol]] can be utilized in an intensive care setting.

#### Pharmacotherapy for Abstinence Maintenance
Once detoxified, patients may require long-term pharmacotherapy to prevent relapse.

| Drug | Mechanism of Action | Clinical Pearls |
| :--- | :--- | :--- |
| **[[Disulfiram]]** | Aldehyde dehydrogenase inhibitor | Causes accumulation of toxic acetaldehyde, resulting in an aversive reaction (flushing, tachycardia, hyperventilation, nausea) if alcohol is consumed. |
| **[[Naltrexone]]** | Opioid receptor antagonist | Blunts opioid-mediated dopamine transmission, reducing the rewarding effects and craving for alcohol. |
| **Acamprosate** | Weak NMDA receptor antagonist & [[Gamma-Aminobutyric Acid\|GABA]] activator | Helps maintain abstinence and prevents relapse, typically dosed at 666 mg 2-3 times daily. |

---

### Toxicity of Other Alcohols

#### Methanol (Wood Alcohol) Toxicity
Methanol is a highly toxic industrial solvent found in antifreeze, paint removers, and adulterated illicit liquor.
*   **Pathophysiology:** It is metabolized by alcohol dehydrogenase to formaldehyde, and subsequently to formic acid, which mediates the severe end-organ toxicity.
*   **Clinical Features:** Symptoms are delayed by 12 hours or more and include severe headache, gastrointestinal distress, and difficulty breathing. Formic acid specifically targets retinal ganglion cells and the optic nerve, causing blurred vision and potentially permanent bilateral blindness. Severe high anion gap [[metabolic acidosis]] and respiratory depression frequently lead to coma or death.

#### Ethylene Glycol Toxicity
Ethylene glycol is another common component in commercial antifreeze.
*   **Pathophysiology:** It is metabolized into toxic acids, primarily oxalic acid and glycolic acid, leading to widespread tissue damage and crystal deposition.
*   **Clinical Features:** Patients present with tachycardia, hypertension, flank pain, high anion gap metabolic acidosis, and prominent [[hypocalcemia]] due to the formation and precipitation of calcium oxalate crystals in the kidneys.

#### Management of Methanol & Ethylene Glycol Poisoning
Immediate intervention is required to block the formation of toxic metabolites.
*   **Antidotal Therapy:** Fomepizole is the drug of choice as it acts as a potent, competitive inhibitor of alcohol dehydrogenase, preventing the formation of toxic metabolites. Alternatively, intravenous ethanol can be administered, as it preferentially competes with the toxic alcohols for the same metabolic enzyme.
*   **Supportive Care & Enhanced Elimination:** Hemodialysis is highly effective and strongly indicated for removing both the parent toxic alcohols and their dangerous acidic metabolites from the blood. Alkalinization of the urine using [[sodium bicarbonate]] is also employed to correct the severe metabolic acidosis.

> [!warning] Diagram Alert
> Flowchart demonstrating the metabolic pathways of Ethanol, Methanol, and Ethylene Glycol via Alcohol Dehydrogenase, highlighting the specific toxic metabolites (Acetaldehyde, Formic Acid, Oxalic Acid) and the exact enzymatic blockade site of Fomepizole.

---

### Mnemonics for Alcohol Toxicity

**"FOMEpizole For Overdoses of Methanol and Ethylene glycol"** 
Reminds you that fomepizole is the specific antidote that blocks the shared enzyme (alcohol dehydrogenase) for both toxic alcohols.

**"Methanol makes you Mute and Mydriatic (Blind)"**
Reminds you of the specific optic nerve toxicity (blindness) associated with formic acid accumulation in methanol poisoning.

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
