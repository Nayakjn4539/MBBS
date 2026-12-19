---
status: pending
tags: []
subject: Pediatrics
topic: Poisoning, Injuries And Acute Accidents
up: 554
---

# Methemoglobinemia

**Definition and Pathophysiology**
*   [[Methemoglobinemia|Methemoglobinemia]] is a potentially life-threatening hematological condition where the [[Iron]] within the [[Hemoglobin]] molecule is oxidized from its normal Ferrous state ($Fe^{2+}$) to the abnormal Ferric state ($Fe^{3+}$).
*   This conformational change severely impairs the ability of hemoglobin to bind and transport oxygen to peripheral tissues, leading to cellular hypoxia. 
*   Normally, the physiologic level of Methemoglobin in the blood is strictly maintained at less than 1% of the total circulating hemoglobin. 
*   Excess Methemoglobin is continuously reduced back into normal functional hemoglobin via an intricate network of endogenous enzyme systems, which include: Cytochrome b5 reductase, Nicotinamide adenine dinucleotide (NADH), Ascorbic acid, [[Glucose-6-phosphate dehydrogenase]] (G6PD), and Glutathione reduction enzymes.
*   Toxic or acquired Methemoglobinemia occurs when these protective reduction mechanisms are completely overwhelmed by exposure to drugs or toxins that cause severe oxidative stress.

> [!warning] Diagram Alert
> Flowchart detailing the oxidation of normal hemoglobin to methemoglobin by oxidative toxins, and the parallel enzymatic reduction pathways attempting to reverse it

**Etiology**
The condition is broadly classified into hereditary and acquired causes. In the context of toxicology and acute pediatric emergencies, acquired causes are far more frequent. 
*   **Common Oxidizing Drugs and Toxins:**
    *   **Local Anesthetics:** [[Lidocaine]], Prilocaine.
    *   **Antimicrobials:** [[Sulfonamides]], Antimalarials (such as [[Chloroquine]], [[Primaquine]]), [[Dapsone]].
    *   **Gastrointestinal Drugs:** [[Metoclopramide]].
    *   **Urinary Analgesics:** Pyridium (Phenazopyridine).
    *   **Chemicals & Environmental Toxins:** Nitrites (often found in contaminated well-water causing "blue baby syndrome"), Aniline dyes (historically implicated in newborn nurseries via marked napkins), Acetanilid, Potassium chlorate.

*Mnemonic to remember common drug causes:* **"SLAM P"**
*   **S**ulfonamides
*   **L**idocaine
*   **A**ntimalarials
*   **M**etoclopramide
*   **P**rilocaine / Pyridium

**Clinical Manifestations**
The severity of the clinical presentation strictly correlates with the percentage of Methemoglobin in the blood. A hallmark of this condition is the presence of central cyanosis that **does not** improve with the administration of 100% supplemental oxygen.

| Methemoglobin Level (%) | Clinical Presentation and Symptoms |
| :--- | :--- |
| **< 15%** | Often asymptomatic. Mild slate-grey skin discoloration may be noted. |
| **15% - 30%** | Noticeable slate-grey Cyanosis (often out of proportion to respiratory distress). Blood drawn may visually appear chocolate-colored. |
| **30% - 50%** | Tissue hypoxia begins: [[Common Respiratory symptoms#Dyspnea\|Dyspnea]], [[Tachycardia]], fatigue, dizziness, headache, weakness. |
| **50% - 70%** | Severe anoxic symptoms: Lethargy, Stupor, Respiratory depression, [[Seizures]], severe [[Metabolic acidosis]], and [[Coma]]. |
| **> 70%** | Imminent Cardiovascular collapse, profound Hypoxemia, and death. |

**Diagnosis and Laboratory Findings**
*   **Blood Appearance:** The drawn venous or arterial blood characteristically appears **chocolate-colored** or dark brown.
*   **Filter Paper Test (Bedside Screen):** A drop of the patient's chocolate-colored blood placed on a filter paper and exposed to 100% oxygen will **not** turn bright red (unlike normal deoxygenated blood which turns red upon oxygen exposure).
*   **Arterial Blood Gas (ABG):** Will deceptively show a normal PaO2 (since dissolved oxygen in the plasma remains completely normal) but a significantly low calculated Oxygen saturation (SpO2) and diminished oxygen-carrying capacity.
*   **Confirmatory Test:** **Multiple wavelength co-oximetry** is the gold standard investigation. It accurately measures the exact percentage of Methemoglobin in the blood compared to total hemoglobin.

**Management and Treatment**
Immediate stabilization of the Airway, Breathing, and Circulation (ABC) is required, followed by decontamination (if applicable) and specific antidote therapy.

**1. General Supportive Care**
*   Immediately discontinue and remove the offending toxic agent.
*   Administer high-flow oxygen. While oxygen alone will not reverse the methemoglobin-induced cyanosis, it maximizes dissolved plasma oxygen and supports borderline tissue perfusion.
*   Establish intravenous (IV) access and monitor vitals and neurological status constantly.

**2. Specific Antidote: Methylene Blue**
*   **Indications:** Symptomatic patients showing signs of hypoxia, or those with asymptomatic Methemoglobin levels generally > 30%.
*   **Dosage:** Administer **1 to 2 mg/kg/dose** as a 1% solution intravenously over 5 minutes. This should be followed by a rapid fluid bolus of 25-30 mL of Normal saline.
*   **Repeat Dosing:** The initial dose can be repeated after 1 hour if clinical symptoms persist or cyanosis does not resolve.
*   **Maximum Dose Limitations:** Do not exceed **7 mg/kg over a 24-hour period**. At supra-therapeutic doses, the oxidizing action of Methylene blue surpasses the reducing action of Leukomethylene blue, paradoxically worsening the Methemoglobinemia.
*   **Contraindications:** Absolutely contraindicated in patients with known **[[Glucose-6-Phosphate dehydrogenase Deficiency|G6PD deficiency]]**, as it can precipitate severe and potentially fatal hemolysis. 

**3. Alternative Therapies**
*   **Ascorbic Acid (Vitamin C):** Can be given orally or IV (200-500 mg/day) as an adjunctive antioxidant reducer. It acts much slower than Methylene blue and is generally utilized when methylene blue is contraindicated.
*   **[[Neonatal Jaundice#Exchange Transfusion|Exchange Transfusion]]:** Reserved for severely toxic patients with extreme levels (>70%), those actively deteriorating despite methylene blue, or in patients with G6PD deficiency where methylene blue cannot be safely used.
*   **Hyperbaric Oxygen Therapy:** Can be considered as a temporizing rescue measure in refractory, life-threatening cases to maximize dissolved plasma oxygen while awaiting exchange transfusion.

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
